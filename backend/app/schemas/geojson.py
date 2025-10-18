"""
GeoJSON schemas for API responses.
"""
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from datetime import datetime


class GeoJSONGeometry(BaseModel):
    """GeoJSON Geometry object."""
    type: str = Field(default="Point", description="Geometry type")
    coordinates: List[float] = Field(description="[longitude, latitude] coordinates")


class GeoJSONProperties(BaseModel):
    """Properties for IoT Station features."""
    station_id: str = Field(description="Station identifier")
    name: str = Field(description="Station name")
    description: Optional[str] = Field(None, description="Station description")
    altitude: Optional[float] = Field(None, description="Altitude in meters")
    station_type: Optional[str] = Field(None, description="Type of station")
    is_active: bool = Field(description="Whether station is active")
    installation_date: Optional[datetime] = Field(None, description="Installation date")
    last_report_at: Optional[datetime] = Field(None, description="Last report timestamp")


class GeoJSONFeature(BaseModel):
    """GeoJSON Feature object."""
    type: str = Field(default="Feature", description="Feature type")
    geometry: GeoJSONGeometry
    properties: GeoJSONProperties
    id: Optional[int] = Field(None, description="Feature ID")


class GeoJSONFeatureCollection(BaseModel):
    """GeoJSON FeatureCollection for IoT stations."""
    type: str = Field(default="FeatureCollection", description="Collection type")
    features: List[GeoJSONFeature] = Field(description="List of features")
    metadata: Optional[Dict[str, Any]] = Field(
        None,
        description="Additional metadata about the collection"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "type": "FeatureCollection",
                "features": [
                    {
                        "type": "Feature",
                        "id": 1,
                        "geometry": {
                            "type": "Point",
                            "coordinates": [-74.0721, 4.7110]
                        },
                        "properties": {
                            "station_id": "BOG-001",
                            "name": "Estación Kennedy",
                            "description": "Estación de monitoreo ambiental",
                            "altitude": 2640.0,
                            "station_type": "air_quality",
                            "is_active": True,
                            "installation_date": "2024-01-15T00:00:00",
                            "last_report_at": "2024-10-17T15:30:00"
                        }
                    }
                ],
                "metadata": {
                    "total_stations": 1,
                    "active_stations": 1,
                    "generated_at": "2024-10-17T15:30:00"
                }
            }
        }
