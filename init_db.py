#!/usr/bin/env python
# filepath: /Users/pranavikasanvi/code/nexa-api/init_db.py
"""
Script to initialize the database for Nexa API
"""
import logging
from app.core.logging_config import configure_logging
from app.core.database import create_database, init_db

if __name__ == "__main__":
    # Configure logging
    configure_logging()
    logger = logging.getLogger(__name__)
    
    logger.info("Starting database initialization...")
    
    # Create database if it doesn't exist
    create_database()
    
    # Initialize database tables
    init_db()
    
    logger.info("Database initialization completed successfully!")
