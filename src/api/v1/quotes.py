import json
import uuid
import os
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session
from src.schemas.quote import QuoteEstimateRequest, QuoteEstimateResponse, JobStatusResponse
from src.tasks.estimation import process_estimation
from src.db.session import SessionLocal
from src.models.print_job import PrintJob

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

@router.post("/estimate", response_model=QuoteEstimateResponse)
async def estimate_cost(
    file: UploadFile = File(...),
    parameters: str = Form(...),
    db: Session = Depends(get_db)
):
    # Load params
    try:
        params = json.loads(parameters)
        req = QuoteEstimateRequest(**params)
    except Exception as e:
        raise HTTPException(status_code=400, detail="Invalid parameters")

    # Create job
    job_id = str(uuid.uuid4())
    job = PrintJob(id=job_id, filename=file.filename, status="pending")
    db.add(job)
    db.commit()

    # Save file
    file_path = os.path.join(UPLOAD_DIR, f"{job_id}.pdf")
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    # Launch Celery task
    process_estimation.delay(job_id)

    return {"job_id": job_id, "status": "pending"}

@router.get("/{job_id}", response_model=JobStatusResponse)
async def get_job_status(job_id: str, db: Session = Depends(get_db)):
    job = db.query(PrintJob).filter(PrintJob.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    # We might need to check if result is available somewhere (Redis? or separate table?)
    # For now, let's assume status is in PrintJob
    return {"job_id": job.id, "status": job.status}
