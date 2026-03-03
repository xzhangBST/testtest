from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.core.config import settings


router = APIRouter()


@router.get("/health")
async def health_check():
    return {
        "status": "ok",
        "app": "bi-semantic-layer",
        "environment": settings.environment,
    }


@router.post("/task")
async def run_task(
    servername: str = Query(..., description="Tableau server name or URL"),
    sitename: str = Query(..., description="Tableau site name"),
    taskname: str = Query(..., description="Task to execute (e.g., registry-refresh)"),
    foldername: Optional[str] = Query(
        None,
        description="Optional Tableau project/folder name; at least one of foldername or workbookname is required",
    ),
    workbookname: Optional[str] = Query(
        None,
        description="Optional Tableau workbook name; at least one of foldername or workbookname is required",
    ),
):
    """
    Trigger a backend task.

    Required:
    - servername
    - sitename
    - taskname

    At least one of:
    - foldername
    - workbookname
    """
    if foldername is None and workbookname is None:
        raise HTTPException(
            status_code=400,
            detail="At least one of 'foldername' or 'workbookname' must be provided.",
        )

    # TODO: Wire this into real task execution / pipeline orchestration.
    return {
        "status": "accepted",
        "servername": servername,
        "sitename": sitename,
        "taskname": taskname,
        "foldername": foldername,
        "workbookname": workbookname,
    }


