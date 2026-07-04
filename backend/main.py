"""
CivicSense AI - Main FastAPI Application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from contextlib import asynccontextmanager

from app.api import complaints, dashboard, ingestion, ml
from app.core.config import settings
from app.core.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    # Startup
    init_db()
    yield
    # Shutdown
    pass


app = FastAPI(
    title="CivicSense AI API",
    description="Intelligent Listening & Prioritization System for Public Services",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(complaints.router, prefix="/api/v1/complaints", tags=["Complaints"])
app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["Dashboard"])
app.include_router(ingestion.router, prefix="/api/v1/ingestion", tags=["Ingestion"])
app.include_router(ml.router, prefix="/api/v1/ml", tags=["ML"])

# AI Metadata router (Responsible AI)
from app.api import ai_metadata
app.include_router(ai_metadata.router, prefix="/api/v1/ai", tags=["AI Metadata"])

# Workflows router (Stakeholder & Workflow Management)
from app.api import workflows
app.include_router(workflows.router, prefix="/api/v1/workflows", tags=["Workflows"])

# Simulations router (Human Impact & Wow Factors)
from app.api import simulations
app.include_router(simulations.router, prefix="/api/v1/simulations", tags=["Simulations"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "CivicSense AI API",
        "version": "1.0.0",
        "status": "operational"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )

