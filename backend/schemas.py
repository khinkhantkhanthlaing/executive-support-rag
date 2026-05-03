from pydantic import BaseModel
import datetime

class IncidentReportBase(BaseModel):
    title: str
    description: str
    priority: str
    customer_tier: str
    category: str

class IncidentReportCreate(IncidentReportBase):
    pass

class IncidentReport(IncidentReportBase):
    id: int
    created_at: datetime.datetime

    class Config:
        orm_mode = True
