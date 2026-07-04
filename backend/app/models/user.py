"""
User model for officers and administrators
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, JSON
from sqlalchemy.sql import func
from app.core.database import Base


class User(Base):
    """User model for officers"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=False)
    role = Column(String(50), nullable=False)  # commissioner, collector, officer, admin
    department = Column(String(100))  # health, sanitation, water, etc.
    jurisdiction_wards = Column(JSON, nullable=True)  # List of ward IDs
    jurisdiction_districts = Column(JSON, nullable=True)  # List of district names
    
    # Authentication
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    
    # Notification preferences
    alert_email_enabled = Column(Boolean, default=True)
    alert_sms_enabled = Column(Boolean, default=False)
    alert_threshold = Column(String(20), default="high")  # critical, high, medium
    
    # Metadata
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    last_login = Column(DateTime, nullable=True)

