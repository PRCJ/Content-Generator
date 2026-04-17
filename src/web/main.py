"""FastAPI backend for Content Generator platform."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from core.models import VideoProject, Platform, VideoStyle
from core.orchestrator import create_mock_project

app = FastAPI(
    title="Content Generator API",
    description="AI-powered video and content creation platform (InVideo alternative)",
    version="0.1.0"
)


class GenerateRequest(BaseModel):
    prompt: str
    platform: Platform = Platform.YOUTUBE_SHORT
    style: VideoStyle = VideoStyle.MODERN
    duration: int = 45
    language: str = "en"


@app.get("/")
async def root():
    return {
        "name": "Content Generator API",
        "status": "running",
        "message": "Like InVideo, but for India and the world.",
        "docs": "/docs"
    }


@app.post("/generate", response_model=VideoProject)
async def generate_video(req: GenerateRequest):
    """Generate a new video project from prompt."""
    if not req.prompt or len(req.prompt) < 10:
        raise HTTPException(400, "Prompt must be at least 10 characters")
    
    project = create_mock_project(
        req.prompt,
        platform=req.platform,
        style=req.style,
        duration=req.duration
    )
    return project


@app.get("/health")
async def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
