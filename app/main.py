from fastapi import FastAPI
import logging
import json
from fastapi.middleware.cors import CORSMiddleware
from app.core.logging_config import configure_logging
from app.core.exceptions import configure_exception_handlers
from app.core.database import create_database, init_db
from app.routers import health, campaign
from app.core.config import get_settings

# Configure logging
logger = logging.getLogger(__name__)
configure_logging()

# Create FastAPI app
app = FastAPI(
    title="Nexa API",
    description="A FastAPI microservice",
    version="0.1.0",
)

# Configure exception handlers
configure_exception_handlers(app)

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Application startup")
    # Create database if it doesn't exist
    create_database()
    # Initialize database tables
    init_db()
    yield
    # Shutdown
    logger.info("Application shutdown")

# Update app to use lifespan
app = FastAPI(
    title="Nexa API",
    description="A FastAPI microservice",
    version="0.1.0",
    lifespan=lifespan
)

# Get settings
settings = get_settings()

# Configure CORS
try:
    origins = settings.CORS_ALLOW_ORIGINS
    # Handle case when origins are provided as a JSON string in env file
    if isinstance(origins, str):
        origins = json.loads(origins)
    
    methods = settings.CORS_ALLOW_METHODS
    if isinstance(methods, str):
        methods = json.loads(methods)
    
    headers = settings.CORS_ALLOW_HEADERS
    if isinstance(headers, str):
        headers = json.loads(headers)
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=methods,
        allow_headers=headers,
    )
    logger.info(f"CORS configured with origins: {origins}")
except Exception as e:
    logger.error(f"Failed to configure CORS: {e}")

# Include routers
app.include_router(health.router)
app.include_router(campaign.router)
