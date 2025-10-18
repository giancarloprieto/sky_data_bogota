"""
Health check endpoint.
"""
import logging
from datetime import datetime
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.core.config import settings
from app.db.session import get_db
from app.schemas.health import HealthCheck

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get(
    "/health",
    response_model=HealthCheck,
    status_code=status.HTTP_200_OK,
    summary="Health Check",
    description="Check the health status of the API and its dependencies"
)
async def health_check(db: Session = Depends(get_db)) -> HealthCheck:
    """
    Health check endpoint.

    Returns the current status of the API and database connection.

    Returns:
        HealthCheck: Health status information
    """
    db_status = "disconnected"

    # Check database connection
    try:
        db.execute(text("SELECT 1"))
        db_status = "connected"
        logger.info("Database health check: OK")
    except Exception as e:
        logger.error(f"Database health check failed: {str(e)}")
        db_status = "error"

    return HealthCheck(
        status="healthy" if db_status == "connected" else "degraded",
        timestamp=datetime.utcnow(),
        version=settings.VERSION,
        environment=settings.ENVIRONMENT,
        database=db_status
    )
