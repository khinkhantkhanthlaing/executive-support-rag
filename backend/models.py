from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
import datetime

Base = declarative_base()

class IncidentReport(Base):
    __tablename__ = "incident_reports"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    priority = Column(String, index=True)
    customer_tier = Column(String, index=True)
    category = Column(String, index=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
