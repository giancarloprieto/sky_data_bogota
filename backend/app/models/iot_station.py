"""
IoT Station model for environmental monitoring stations.
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text
from geoalchemy2 import Geometry

from app.db.session import Base


class IoTStation(Base):
    """
    Represents an IoT environmental monitoring station.

    Attributes:
        id: Unique identifier for the station
        station_id: External station identifier (e.g., from device)
        name: Human-readable name for the station
        description: Detailed description of the station
        latitude: Latitude coordinate
        longitude: Longitude coordinate
        location: PostGIS geometry point (SRID 4326)
        altitude: Altitude in meters above sea level
        station_type: Type of monitoring station
        is_active: Whether the station is currently active
        installation_date: Date when the station was installed
        last_report_at: Timestamp of the last data report
        created_at: Record creation timestamp
        updated_at: Record update timestamp
    """

    __tablename__ = "iot_stations"

    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(String(100), unique=True, index=True, nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    # Geographic coordinates
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    location = Column(Geometry(geometry_type='POINT', srid=4326), nullable=True)
    altitude = Column(Float, nullable=True)

    # Station metadata
    station_type = Column(String(50), nullable=True)  # e.g., 'air_quality', 'weather', 'noise'
    is_active = Column(Boolean, default=True, nullable=False)

    # Timestamps
    installation_date = Column(DateTime, nullable=True)
    last_report_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<IoTStation(id={self.id}, station_id='{self.station_id}', name='{self.name}')>"
