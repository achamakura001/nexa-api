from sqlalchemy.orm import Session
from app.schemas.campaign import CampaignCreate
from app.models.campaign import Campaign

class CampaignService:
    @staticmethod
    async def create_campaign(db: Session, campaign: CampaignCreate) -> Campaign:
        db_campaign = Campaign(
            campaign_id=campaign.campaign_id,
            domain=campaign.domain,
            audience_model=campaign.audience_model,
            email_address=campaign.email_address,
            description=campaign.description
        )
        db.add(db_campaign)
        db.commit()
        db.refresh(db_campaign)
        return db_campaign
        
    @staticmethod
    async def get_all_campaigns(db: Session) -> list[Campaign]:
        """
        Retrieve all campaigns from the database
        """
        return db.query(Campaign).all()
