from sqlalchemy import Column, Integer, String, JSON, DateTime, func, Boolean  # ← added Boolean
from core.database import Base

class Automation(Base):
    __tablename__ = "automations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    trigger = Column(String, nullable=False)
    action = Column(String, nullable=False)
    config = Column(JSON, nullable=True)
    schedule_cron = Column(String, nullable=True)          
    enabled = Column(Boolean, nullable=False, default=True) 
    created_at = Column(DateTime(timezone=True), server_default=func.now())