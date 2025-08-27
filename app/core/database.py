from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base
from contextlib import asynccontextmanager
import logging
import os
from typing import AsyncGenerator
from fastapi import Depends

logger = logging.getLogger(__name__)

# Get database connection from environment variables
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://qauser:qauser2025@localhost:3306/nexa_api"
)

# Create SQLAlchemy engine
engine = create_engine(DATABASE_URL)

# Create SessionLocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create Base class
Base = declarative_base()

def init_db():
    """
    Initialize database by creating all tables defined in SQLAlchemy models
    """
    # Import all models here to ensure they are registered with Base
    from app.models import campaign
    
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created")

def create_database():
    """
    Create the MySQL database if it doesn't exist
    """
    try:
        # For SQLAlchemy 1.4+
        from sqlalchemy.engine.url import make_url
    except ImportError:
        # For SQLAlchemy 2.0+
        from sqlalchemy.engine import make_url
        
    url = make_url(DATABASE_URL)
    db_name = url.database
    
    # Try to create the database using direct MySQL command
    try:
        import pymysql
        conn = pymysql.connect(
            host=url.host,
            user=url.username,
            password=url.password,
            port=url.port or 3306
        )
        with conn.cursor() as cursor:
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`")
        conn.close()
        logger.info(f"Database '{db_name}' created (if not exist)")
        return
    except Exception as e:
        logger.error(f"Could not create database using pymysql: {e}")
    
    # Fall back to SQLAlchemy method
    try:
        # Create a temporary engine without specifying database
        try:
            # SQLAlchemy 1.4 style
            root_url = url.set(database=None)
        except AttributeError:
            # SQLAlchemy 2.0 style
            root_url = url.replace(database=None)
            
        tmp_engine = create_engine(str(root_url))
        
        with tmp_engine.connect() as conn:
            conn.execute(text(f"CREATE DATABASE IF NOT EXISTS `{db_name}`"))
            logger.info(f"Database '{db_name}' created (if not exist)")
        
        tmp_engine.dispose()
    except Exception as e:
        logger.error(f"Could not create database: {e}")
        logger.info(f"Attempting to connect directly to database '{db_name}'")
        # We'll just try to continue and see if the database already exists

def get_db():
    """
    Dependency function that yields db sessions
    """
    db = SessionLocal()
    try:
        logger.debug("Database session created")
        yield db
    finally:
        logger.debug("Database session closed")
        db.close()
