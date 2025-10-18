"""
Health check schemas.
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class HealthCheck(BaseModel):
    """Health check response schema."""
    status: str = Field(description="Service status")
    timestamp: datetime = Field(description="Current timestamp")
    version: str = Field(description="API version")
    environment: str = Field(description="Deployment environment")
    database: Optional[str] = Field(None, description="Database connection status")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "healthy",
                "timestamp": "2024-10-17T15:30:00",
                "version": "1.0.0",
                "environment": "production",
                "database": "connected"
            }
        }
