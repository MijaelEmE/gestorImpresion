from pydantic import BaseModel
from typing import Optional

class QuoteEstimateRequest(BaseModel):
    paper_type: str
    mode: str  # simplex|duplex
    quantity: int

class QuoteEstimateResponse(BaseModel):
    job_id: str
    status: str

class JobStatusResponse(BaseModel):
    job_id: str
    status: str
    result: Optional[dict] = None
