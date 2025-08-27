from pydantic import BaseModel, EmailStr, Field, field_validator
from uuid import UUID, uuid4
import html
from typing import Optional, List

class CampaignCreate(BaseModel):
    campaign_id: Optional[UUID] = Field(default_factory=uuid4)
    domain: str = Field(..., min_length=1)
    audience_model: str = Field(..., min_length=1)
    email_address: EmailStr
    description: str = Field(..., min_length=1)

    @field_validator('domain', 'audience_model', 'description')
    @classmethod
    def prevent_xss(cls, v: str) -> str:
        # Escape HTML to prevent XSS
        escaped = html.escape(v)
        if escaped != v:
            raise ValueError("HTML tags are not allowed in this field")
        return v

from pydantic import ConfigDict

class CampaignResponse(CampaignCreate):
    model_config = ConfigDict(from_attributes=True)

class CampaignListResponse(BaseModel):
    """Response model for a list of campaigns"""
    campaigns: List[CampaignResponse]
    count: int
    
    model_config = ConfigDict(from_attributes=True)
