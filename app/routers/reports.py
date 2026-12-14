from fastapi import APIRouter
from typing import Optional

router = APIRouter(prefix="/api/reports", tags=["Raporty"])

# TODO (Etap 2/3): endpointy zgodnie z docs/endpoints.md
@router.get("")
def list_reports():
    pass

@router.post("", status_code=201)
def create_report():
    pass

@router.get("/{report_id}")
def get_report(report_id: int, format: Optional[str] = None):
    pass

@router.delete("/{report_id}", status_code=204)
def delete_report(report_id: int):
    pass