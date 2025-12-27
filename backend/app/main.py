from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from .api import auth, habits, tracking, analytics, reminders
from .core.database import engine, Base
from .core.scheduler import start_scheduler, stop_scheduler
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create database tables
Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle startup and shutdown events"""
    # Startup
    logger.info("Starting Habit Tracker API...")
    start_scheduler()
    logger.info("✓ Application started successfully")
    
    yield
    
    # Shutdown
    logger.info("Shutting down Habit Tracker API...")
    stop_scheduler()
    logger.info("✓ Application stopped successfully")


app = FastAPI(
    title="Habit Tracker API",
    description="Backend API for Habit Tracker application with automated reminders and streak management",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(habits.router)
app.include_router(tracking.router)
app.include_router(analytics.router)
app.include_router(reminders.router)


@app.get("/")
def root():
    return {
        "message": "Habit Tracker API",
        "status": "running",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    from .core.scheduler import scheduler
    return {
        "status": "healthy",
        "database": "connected",
        "scheduler": "running" if scheduler.running else "stopped",
        "scheduled_jobs": len(scheduler.get_jobs())
    }


@app.get("/scheduler/status")
def scheduler_status():
    """Get detailed scheduler status"""
    from .core.scheduler import scheduler
    
    jobs = []
    for job in scheduler.get_jobs():
        jobs.append({
            "id": job.id,
            "name": job.name,
            "next_run": str(job.next_run_time) if job.next_run_time else None
        })
    
    return {
        "running": scheduler.running,
        "jobs": jobs
    }


@app.post("/scheduler/trigger/{job_id}")
def trigger_job(job_id: str):
    """Manually trigger a scheduled job (for testing)"""
    from .core.scheduler import (
        trigger_reminders_now,
        trigger_streak_reset_now,
        trigger_streak_warnings_now
    )
    
    if job_id == "reminders":
        trigger_reminders_now()
        return {"message": "Reminder check triggered"}
    elif job_id == "streak_reset":
        trigger_streak_reset_now()
        return {"message": "Streak reset triggered"}
    elif job_id == "streak_warnings":
        trigger_streak_warnings_now()
        return {"message": "Streak warnings triggered"}
    else:
        return {"error": "Invalid job_id. Use: reminders, streak_reset, or streak_warnings"}
