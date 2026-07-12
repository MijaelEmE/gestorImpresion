from sqlalchemy import Column, Integer, String, DateTime, Enum
from src.db.session import Base
import datetime
import uuid

class PrintJob(Base):
    __tablename__ = "print_jobs"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    filename = Column(String)
    status = Column(String, default="pending")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
