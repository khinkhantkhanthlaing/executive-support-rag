from sqlalchemy.orm import Session
import models
import schemas

def create_incident_report(db: Session, report: schemas.IncidentReportCreate):
    db_report = models.IncidentReport(**report.dict())
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report

def get_incident_reports(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.IncidentReport).offset(skip).limit(limit).all()
