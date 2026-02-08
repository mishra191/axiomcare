from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
import redis
import httpx
from datetime import datetime

from app.db.session import get_db
from app.config import settings

router = APIRouter()

@router.get("/health")
async def health_check():
    """
    Basic health check endpoint.
    Returns service status and timestamp.
    """
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "timestamp": datetime.utcnow().isoformat()
    }

@router.get("/health/db")
async def database_health(db: Session = Depends(get_db)):
    """
    Check PostgreSQL database connectivity.
    """
    try:
        # Execute a simple query to test connection
        db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "service": "PostgreSQL",
            "message": "Database connection successful"
        }
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "service": "PostgreSQL",
                "error": str(e)
            }
        )

@router.get("/health/redis")
async def redis_health():
    """
    Check Redis connectivity.
    """
    try:
        r = redis.from_url(settings.REDIS_URL)
        r.ping()
        return {
            "status": "healthy",
            "service": "Redis",
            "message": "Redis connection successful"
        }
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "service": "Redis",
                "error": str(e)
            }
        )

@router.get("/health/chromadb")
async def chromadb_health():
    """
    Check ChromaDB connectivity.
    """
    try:
        # Simple HTTP check to verify ChromaDB is running
        async with httpx.AsyncClient() as client:
            chroma_url = f"http://{settings.CHROMA_HOST}:{settings.CHROMA_PORT}/api/v1"
            response = await client.get(chroma_url, timeout=5.0)
            # ChromaDB is running if we get any response (even 404)
            # Connection errors would raise an exception

        return {
            "status": "healthy",
            "service": "ChromaDB",
            "message": "ChromaDB connection successful"
        }
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "service": "ChromaDB",
                "error": str(e)
            }
        )

@router.get("/health/all")
async def all_health_checks(db: Session = Depends(get_db)):
    """
    Comprehensive health check for all services.
    Returns status for PostgreSQL, Redis, and ChromaDB.
    """
    health_status = {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "services": {}
    }

    # Check PostgreSQL
    try:
        db.execute(text("SELECT 1"))
        health_status["services"]["postgres"] = {
            "status": "healthy",
            "message": "Connected"
        }
    except Exception as e:
        health_status["status"] = "degraded"
        health_status["services"]["postgres"] = {
            "status": "unhealthy",
            "error": str(e)
        }

    # Check Redis
    try:
        r = redis.from_url(settings.REDIS_URL)
        r.ping()
        health_status["services"]["redis"] = {
            "status": "healthy",
            "message": "Connected"
        }
    except Exception as e:
        health_status["status"] = "degraded"
        health_status["services"]["redis"] = {
            "status": "unhealthy",
            "error": str(e)
        }

    # Check ChromaDB
    try:
        async with httpx.AsyncClient() as client:
            chroma_url = f"http://{settings.CHROMA_HOST}:{settings.CHROMA_PORT}/api/v1"
            await client.get(chroma_url, timeout=5.0)

        health_status["services"]["chromadb"] = {
            "status": "healthy",
            "message": "Connected"
        }
    except Exception as e:
        health_status["status"] = "degraded"
        health_status["services"]["chromadb"] = {
            "status": "unhealthy",
            "error": str(e)
        }

    return health_status
