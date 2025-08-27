from sqlalchemy import Column, String
from sqlalchemy.dialects.mysql import CHAR
from uuid import uuid4
from app.core.database import Base

class Campaign(Base):
    __tablename__ = "campaign_master"

    campaign_id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid4()))
    domain = Column(String(255), nullable=False)
    audience_model = Column(String(255), nullable=False)
    email_address = Column(String(255), nullable=False)
    description = Column(String(1000), nullable=False)
