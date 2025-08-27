import os

# Test database URL
TEST_DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/nexa_api_test"

def get_test_db_url():
    """Get test database URL"""
    return os.getenv("TEST_DATABASE_URL", TEST_DATABASE_URL)

__all__ = ['get_test_db_url']
