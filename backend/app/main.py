from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.api.v1 import health

# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    description="Healthcare RAG Platform with Explainable AI and Compliance Intelligence",
    version="0.1.0",
    debug=settings.DEBUG
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(
    health.router,
    prefix=settings.API_V1_PREFIX,
    tags=["health"]
)

@app.get("/")
async def root():
    """
    Root endpoint providing basic API information.
    """
    return {
        "name": settings.APP_NAME,
        "version": "0.1.0",
        "description": "Healthcare RAG Platform with Explainable AI and Compliance Intelligence",
        "docs_url": "/docs",
        "health_check": f"{settings.API_V1_PREFIX}/health"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8001,
        reload=settings.DEBUG
    )
