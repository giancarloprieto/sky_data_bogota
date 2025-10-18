"""
Main FastAPI application.
Optimized for AWS Lambda deployment using Mangum.
"""
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from mangum import Mangum

from app.core.config import settings
from app.api.v1.api import api_router

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI application
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="""
    API for Sky Data Bogota - Environmental Monitoring Network

    This API provides access to IoT environmental monitoring stations data
    in Bogotá, Colombia. It includes endpoints for retrieving station locations
    and environmental measurements in GeoJSON format.

    ## Features

    * **Health Check**: Monitor API status and database connectivity
    * **GeoJSON Endpoints**: Get station locations in GeoJSON format for mapping
    * **IoT Station Data**: Access environmental monitoring data

    ## Station Types

    * `air_quality`: Air quality monitoring stations
    * `weather`: Weather monitoring stations
    * `noise`: Noise level monitoring stations
    """,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API router
app.include_router(api_router, prefix=settings.API_V1_STR)


@app.on_event("startup")
async def startup_event():
    """Application startup tasks."""
    logger.info(f"Starting {settings.PROJECT_NAME} v{settings.VERSION}")
    logger.info(f"Environment: {settings.ENVIRONMENT}")
    logger.info(f"API docs available at /docs")


@app.on_event("shutdown")
async def shutdown_event():
    """Application shutdown tasks."""
    logger.info(f"Shutting down {settings.PROJECT_NAME}")


@app.get("/", tags=["root"])
async def root():
    """Root endpoint."""
    return {
        "name": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "docs": "/docs",
        "health": f"{settings.API_V1_STR}/health"
    }


# Lambda handler using Mangum
# This allows the FastAPI app to run on AWS Lambda
handler = Mangum(app, lifespan="off")
