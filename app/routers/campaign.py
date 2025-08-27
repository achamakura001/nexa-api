from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from app.schemas.campaign import CampaignCreate, CampaignResponse
from app.core.database import get_db
from app.core.services import CampaignService
import logging

router = APIRouter(
    prefix="/campaigns",
    tags=["Campaigns"],
)

logger = logging.getLogger(__name__)

@router.post("/", 
            status_code=status.HTTP_201_CREATED, 
            response_model=CampaignResponse)
async def create_campaign(
    campaign: CampaignCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new campaign with validation
    """
    try:
        logger.info(f"Creating campaign with ID: {campaign.campaign_id}")
        result = await CampaignService.create_campaign(db, campaign)
        return result
    except Exception as e:
        logger.error(f"Error creating campaign: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error creating campaign"
        )
