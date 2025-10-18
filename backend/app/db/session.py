"""
Database session management using SQLAlchemy.
Connection pooling optimized for AWS Lambda.
"""
import logging
from typing import Generator
from sqlalchemy import create_engine, event, Engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import NullPool

from app.core.config import settings
from app.core.secrets import secrets_manager

logger = logging.getLogger(__name__)

# Base class for SQLAlchemy models
Base = declarative_base()

# Global engine variable
_engine: Engine = None


def get_database_url() -> str:
    """
    Construct database URL from settings.

    Returns:
        Database connection string
    """
    # Ensure credentials are loaded
    if not settings.DB_HOST:
        secrets_manager.get_database_credentials()

    # PostgreSQL connection string
    return (
        f"postgresql://{settings.DB_USER}:{settings.DB_PASSWORD}"
        f"@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"
    )


def create_db_engine() -> Engine:
    """
    Create SQLAlchemy engine optimized for AWS Lambda.

    AWS Lambda best practices:
    - Use NullPool to avoid connection pooling issues
    - Lambda instances are reused, but connections should be short-lived
    - Each invocation should establish and close its own connection

    Returns:
        SQLAlchemy Engine instance
    """
    database_url = get_database_url()

    # Use NullPool for Lambda - no connection pooling
    engine = create_engine(
        database_url,
        poolclass=NullPool,
        echo=False,
        connect_args={
            "connect_timeout": 10,
            "application_name": "sky_data_api"
        }
    )

    # Add connection event listeners for logging
    @event.listens_for(engine, "connect")
    def receive_connect(dbapi_conn, connection_record):
        logger.info("Database connection established")

    @event.listens_for(engine, "close")
    def receive_close(dbapi_conn, connection_record):
        logger.info("Database connection closed")

    return engine


def get_engine() -> Engine:
    """
    Get or create database engine (singleton pattern).

    Returns:
        SQLAlchemy Engine instance
    """
    global _engine
    if _engine is None:
        _engine = create_db_engine()
    return _engine


# Session factory
def get_session_factory() -> sessionmaker:
    """
    Create session factory.

    Returns:
        SQLAlchemy sessionmaker
    """
    engine = get_engine()
    return sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """
    Dependency for getting database sessions in FastAPI endpoints.

    Yields:
        SQLAlchemy Session instance

    Example:
        @app.get("/items")
        def read_items(db: Session = Depends(get_db)):
            return db.query(Item).all()
    """
    SessionLocal = get_session_factory()
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """
    Initialize database tables.
    Should be called during application startup.
    """
    try:
        engine = get_engine()
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {str(e)}")
        raise
