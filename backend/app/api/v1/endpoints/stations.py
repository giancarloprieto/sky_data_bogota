"""
IoT Stations endpoints - GeoJSON API.
"""
import logging
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.geojson import GeoJSONFeatureCollection, GeoJSONFeature
from app.services.geojson_service import GeoJSONService

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get(
    "/stations/geojson",
    response_model=GeoJSONFeatureCollection,
    status_code=status.HTTP_200_OK,
    summary="Get IoT Stations as GeoJSON",
    description="Retrieve all IoT monitoring stations as a GeoJSON FeatureCollection"
)
async def get_stations_geojson(
    active_only: bool = Query(
        default=True,
        description="Filter to return only active stations"
    ),
    station_type: Optional[str] = Query(
        default=None,
        description="Filter by station type (e.g., 'air_quality', 'weather', 'noise')"
    ),
    db: Session = Depends(get_db)
) -> GeoJSONFeatureCollection:
    """
    Get all IoT stations as GeoJSON FeatureCollection.

    This endpoint returns geographic data for all monitoring stations
    in GeoJSON format, suitable for mapping applications.

    Query Parameters:
        - active_only: Return only active stations (default: True)
        - station_type: Filter by station type (optional)

    Returns:
        GeoJSONFeatureCollection with station data
    """
    try:
        geojson = GeoJSONService.get_stations_geojson(
            db=db,
            active_only=active_only,
            station_type=station_type
        )

        logger.info(
            f"Retrieved {len(geojson.features)} stations "
            f"(active_only={active_only}, type={station_type})"
        )

        return geojson

    except Exception as e:
        logger.error(f"Error retrieving stations GeoJSON: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve stations data"
        )


@router.get(
    "/stations/{station_id}/geojson",
    response_model=GeoJSONFeature,
    status_code=status.HTTP_200_OK,
    summary="Get Single Station as GeoJSON",
    description="Retrieve a specific IoT station as a GeoJSON Feature"
)
async def get_station_geojson(
    station_id: str,
    db: Session = Depends(get_db)
) -> GeoJSONFeature:
    """
    Get a single IoT station as GeoJSON Feature.

    Path Parameters:
        - station_id: Unique identifier for the station

    Returns:
        GeoJSON Feature with station data

    Raises:
        404: Station not found
    """
    try:
        feature = GeoJSONService.get_station_by_id_geojson(
            db=db,
            station_id=station_id
        )

        if not feature:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Station '{station_id}' not found"
            )

        logger.info(f"Retrieved station '{station_id}' as GeoJSON")
        return feature

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving station '{station_id}': {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve station data"
        )
