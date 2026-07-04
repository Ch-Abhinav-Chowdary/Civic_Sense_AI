"""
Ingestion Service - Multi-channel complaint ingestion
"""
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from fastapi import BackgroundTasks

from app.schemas.ingestion import (
    TwitterIngestionRequest, WhatsAppIngestionRequest,
    PortalIngestionRequest, CallCenterIngestionRequest,
    IngestionResponse
)
from app.schemas.complaint import ComplaintCreate
from app.services.complaint_service import ComplaintService
from app.ingestion.twitter_ingester import TwitterIngester
from app.ingestion.whatsapp_ingester import WhatsAppIngester
from app.ingestion.portal_ingester import PortalIngester
from app.ingestion.call_center_ingester import CallCenterIngester


class IngestionService:
    """Service for multi-channel ingestion"""
    
    def __init__(self, db: Session):
        self.db = db
        self.twitter_ingester = TwitterIngester()
        self.whatsapp_ingester = WhatsAppIngester()
        self.portal_ingester = PortalIngester()
        self.call_center_ingester = CallCenterIngester()
        self.complaint_service = ComplaintService(db)
    
    async def ingest_twitter(
        self,
        request: TwitterIngestionRequest,
        background_tasks: BackgroundTasks
    ) -> IngestionResponse:
        """Ingest complaints from Twitter/X"""
        try:
            # Process tweets
            complaints_data = await self.twitter_ingester.process_tweets(
                request.tweets,
                keywords=request.keywords,
                geo_bounds=request.geo_bounds
            )
            
            # Create complaints
            created = 0
            errors = []
            for complaint_data in complaints_data:
                try:
                    complaint_create = ComplaintCreate(**complaint_data)
                    await self.complaint_service.create_complaint(complaint_create)
                    created += 1
                except Exception as e:
                    errors.append(f"Error creating complaint: {str(e)}")
            
            return IngestionResponse(
                success=True,
                complaints_created=created,
                complaints_processed=len(complaints_data),
                errors=errors if errors else None,
                message=f"Successfully ingested {created} complaints from Twitter"
            )
        except Exception as e:
            return IngestionResponse(
                success=False,
                complaints_created=0,
                complaints_processed=0,
                errors=[str(e)],
                message="Failed to ingest Twitter complaints"
            )
    
    async def ingest_whatsapp(
        self,
        request: WhatsAppIngestionRequest,
        background_tasks: BackgroundTasks
    ) -> IngestionResponse:
        """Ingest complaints from WhatsApp"""
        try:
            complaint_data = await self.whatsapp_ingester.process_message(
                request.message_text,
                sender_phone=request.sender_phone,
                timestamp=request.timestamp,
                location=request.location,
                media_urls=request.media_urls
            )
            
            complaint_create = ComplaintCreate(**complaint_data)
            await self.complaint_service.create_complaint(complaint_create)
            
            return IngestionResponse(
                success=True,
                complaints_created=1,
                complaints_processed=1,
                message="Successfully ingested WhatsApp complaint"
            )
        except Exception as e:
            return IngestionResponse(
                success=False,
                complaints_created=0,
                complaints_processed=0,
                errors=[str(e)],
                message="Failed to ingest WhatsApp complaint"
            )
    
    async def ingest_portal(
        self,
        request: PortalIngestionRequest,
        background_tasks: BackgroundTasks
    ) -> IngestionResponse:
        """Ingest complaints from government portal"""
        try:
            complaints_data = await self.portal_ingester.process_complaints(
                request.complaints,
                source_portal=request.source_portal,
                format=request.format
            )
            
            created = 0
            errors = []
            for complaint_data in complaints_data:
                try:
                    complaint_create = ComplaintCreate(**complaint_data)
                    await self.complaint_service.create_complaint(complaint_create)
                    created += 1
                except Exception as e:
                    errors.append(f"Error creating complaint: {str(e)}")
            
            return IngestionResponse(
                success=True,
                complaints_created=created,
                complaints_processed=len(complaints_data),
                errors=errors if errors else None,
                message=f"Successfully ingested {created} complaints from portal"
            )
        except Exception as e:
            return IngestionResponse(
                success=False,
                complaints_created=0,
                complaints_processed=0,
                errors=[str(e)],
                message="Failed to ingest portal complaints"
            )
    
    async def ingest_call_center(
        self,
        request: CallCenterIngestionRequest,
        background_tasks: BackgroundTasks
    ) -> IngestionResponse:
        """Ingest complaints from call center transcripts"""
        try:
            complaint_data = await self.call_center_ingester.process_transcript(
                request.transcript_text,
                call_id=request.call_id,
                caller_phone=request.caller_phone,
                timestamp=request.timestamp,
                duration_seconds=request.duration_seconds
            )
            
            complaint_create = ComplaintCreate(**complaint_data)
            await self.complaint_service.create_complaint(complaint_create)
            
            return IngestionResponse(
                success=True,
                complaints_created=1,
                complaints_processed=1,
                message="Successfully ingested call center complaint"
            )
        except Exception as e:
            return IngestionResponse(
                success=False,
                complaints_created=0,
                complaints_processed=0,
                errors=[str(e)],
                message="Failed to ingest call center complaint"
            )
    
    async def ingest_batch(
        self,
        complaints: List[Dict[str, Any]],
        background_tasks: BackgroundTasks
    ) -> IngestionResponse:
        """Batch ingest complaints from any source"""
        created = 0
        errors = []
        
        for complaint_data in complaints:
            try:
                complaint_create = ComplaintCreate(**complaint_data)
                await self.complaint_service.create_complaint(complaint_create)
                created += 1
            except Exception as e:
                errors.append(f"Error creating complaint: {str(e)}")
        
        return IngestionResponse(
            success=created > 0,
            complaints_created=created,
            complaints_processed=len(complaints),
            errors=errors if errors else None,
            message=f"Batch ingested {created} complaints"
        )

