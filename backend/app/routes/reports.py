
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.report import EnvironmentalReport
from app.schemas.report import ReportCreate, ReportResponse

router = APIRouter(
    prefix="/api/v1/reports",
    tags=["Environmental Reports"]
)


@router.post("/", response_model=ReportResponse, status_code=201)
def create_report(
    report: ReportCreate,
    db: Session = Depends(get_db)
):
    """Create a new environmental report."""

    new_report = EnvironmentalReport(
        title=report.title,
        description=report.description,
        category=report.category,
        latitude=report.latitude,
        longitude=report.longitude
    )

    db.add(new_report)
    db.commit()
    db.refresh(new_report)

    return new_report


@router.get("/", response_model=List[ReportResponse])
def get_reports(db: Session = Depends(get_db)):
    """Retrieve all environmental reports."""

    return (
        db.query(EnvironmentalReport)
        .order_by(EnvironmentalReport.created_at.desc())
        .all()
    )


@router.get("/{report_id}", response_model=ReportResponse)
def get_report(
    report_id: int,
    db: Session = Depends(get_db)
):
    """Retrieve an individual environmental report."""

    report = (
        db.query(EnvironmentalReport)
        .filter(EnvironmentalReport.id == report_id)
        .first()
    )

    if report is None:
        raise HTTPException(
            status_code=404,
            detail="Environmental report not found"
        )

    return report
