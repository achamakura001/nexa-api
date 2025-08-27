from fastapi import APIRouter, status
from datetime import datetime, UTC
import logging

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)

logger = logging.getLogger(__name__)

@router.get("/", status_code=status.HTTP_200_OK)
async def health_check():
    """Health check endpoint to verify service status."""
    logger.debug("Health check requested")
    return {
        "status": "healthy",
        "timestamp": datetime.now(UTC).isoformat(),
        "service": "nexa-api"
    }
