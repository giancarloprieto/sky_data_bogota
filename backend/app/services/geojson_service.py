"""
Service for generating GeoJSON data from IoT stations.
"""
import logging
from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy.orm import Session

from app.models.iot_station import IoTStation
from app.schemas.geojson import (
    GeoJSONFeatureCollection,
    GeoJSONFeature,
    GeoJSONGeometry,
    GeoJSONProperties
)

logger = logging.getLogger(__name__)


class GeoJSONService:
    """Service for generating GeoJSON from IoT station data."""

    @staticmethod
    def station_to_feature(station: IoTStation) -> GeoJSONFeature:
        """
        Convert an IoTStation model to a GeoJSON Feature.

        Args:
            station: IoTStation database model

        Returns:
            GeoJSON Feature object
        """
        geometry = GeoJSONGeometry(
            type="Point",
            coordinates=[station.longitude, station.latitude]
        )

        properties = GeoJSONProperties(
            station_id=station.station_id,
            name=station.name,
            description=station.description,
            altitude=station.altitude,
            station_type=station.station_type,
            is_active=station.is_active,
            installation_date=station.installation_date,
            last_report_at=station.last_report_at
        )

        return GeoJSONFeature(
            type="Feature",
            id=station.id,
            geometry=geometry,
            properties=properties
        )

    @staticmethod
    def get_stations_geojson(
        db: Session,
        active_only: bool = True,
        station_type: Optional[str] = None
    ) -> GeoJSONFeatureCollection:
        """
        Get all IoT stations as a GeoJSON FeatureCollection.

        Args:
            db: Database session
            active_only: If True, only return active stations
            station_type: Filter by station type (optional)

        Returns:
            GeoJSON FeatureCollection with all stations
        """
        try:
            # Build query
            query = db.query(IoTStation)

            # Apply filters
            if active_only:
                query = query.filter(IoTStation.is_active == True)

            if station_type:
                query = query.filter(IoTStation.station_type == station_type)

            # Execute query
            stations = query.all()

            # Convert to GeoJSON features
            features = [
                GeoJSONService.station_to_feature(station)
                for station in stations
            ]

            # Generate metadata
            metadata = {
                "total_stations": len(features),
                "active_stations": sum(1 for f in features if f.properties.is_active),
                "generated_at": datetime.utcnow().isoformat(),
                "filters": {
                    "active_only": active_only,
                    "station_type": station_type
                }
            }

            logger.info(f"Generated GeoJSON for {len(features)} stations")

            return GeoJSONFeatureCollection(
                type="FeatureCollection",
                features=features,
                metadata=metadata
            )

        except Exception as e:
            logger.error(f"Error generating GeoJSON: {str(e)}")
            raise

    @staticmethod
    def get_station_by_id_geojson(
        db: Session,
        station_id: str
    ) -> Optional[GeoJSONFeature]:
        """
        Get a single IoT station as a GeoJSON Feature.

        Args:
            db: Database session
            station_id: Station identifier

        Returns:
            GeoJSON Feature or None if not found
        """
        try:
            station = db.query(IoTStation).filter(
                IoTStation.station_id == station_id
            ).first()

            if not station:
                logger.warning(f"Station '{station_id}' not found")
                return None

            return GeoJSONService.station_to_feature(station)

        except Exception as e:
            logger.error(f"Error retrieving station '{station_id}': {str(e)}")
            raise
