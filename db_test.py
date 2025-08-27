#!/usr/bin/env python
# filepath: /Users/pranavikasanvi/code/nexa-api/db_test.py
"""
Script to test database operations for Nexa API
"""
import logging
import sys
from app.core.logging_config import configure_logging
from app.core.database import get_db, create_database, init_db
from app.models.campaign import Campaign
from uuid import uuid4

# Configure logging
configure_logging()
logger = logging.getLogger(__name__)

def test_database_connection():
    """Test database connection"""
    logger.info("Testing database connection...")
    try:
        db = next(get_db())
        logger.info("Database connection successful")
        return db
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        sys.exit(1)

def test_crud_operations(db):
    """Test Create, Read, Update, Delete operations"""
    logger.info("Testing CRUD operations...")
    
    # Create a test campaign
    test_id = str(uuid4())
    test_campaign = Campaign(
        campaign_id=test_id,
        domain="test-domain.com",
        audience_model="test-model",
        email_address="test@example.com",
        description="Test campaign created by db_test.py"
    )
    
    # Create
    logger.info("Testing CREATE operation...")
    try:
        db.add(test_campaign)
        db.commit()
        logger.info("CREATE operation successful")
    except Exception as e:
        db.rollback()
        logger.error(f"CREATE operation failed: {e}")
        sys.exit(1)
    
    # Read
    logger.info("Testing READ operation...")
    try:
        fetched_campaign = db.query(Campaign).filter(Campaign.campaign_id == test_id).first()
        if fetched_campaign:
            logger.info(f"READ operation successful: {fetched_campaign.domain}")
        else:
            logger.error("READ operation failed: Campaign not found")
            sys.exit(1)
    except Exception as e:
        logger.error(f"READ operation failed: {e}")
        sys.exit(1)
    
    # Update
    logger.info("Testing UPDATE operation...")
    try:
        fetched_campaign.domain = "updated-domain.com"
        db.commit()
        updated_campaign = db.query(Campaign).filter(Campaign.campaign_id == test_id).first()
        if updated_campaign.domain == "updated-domain.com":
            logger.info("UPDATE operation successful")
        else:
            logger.error("UPDATE operation failed: Domain not updated")
            sys.exit(1)
    except Exception as e:
        db.rollback()
        logger.error(f"UPDATE operation failed: {e}")
        sys.exit(1)
    
    # Delete
    logger.info("Testing DELETE operation...")
    try:
        db.delete(updated_campaign)
        db.commit()
        deleted_campaign = db.query(Campaign).filter(Campaign.campaign_id == test_id).first()
        if deleted_campaign is None:
            logger.info("DELETE operation successful")
        else:
            logger.error("DELETE operation failed: Campaign not deleted")
            sys.exit(1)
    except Exception as e:
        db.rollback()
        logger.error(f"DELETE operation failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    logger.info("Starting database tests...")
    
    # Create database if it doesn't exist
    create_database()
    
    # Initialize database tables
    init_db()
    
    # Test database connection
    db = test_database_connection()
    
    # Test CRUD operations
    test_crud_operations(db)
    
    logger.info("All database tests completed successfully!")
