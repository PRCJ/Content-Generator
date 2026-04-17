"""FastAPI backend for Content Generator platform (InVideo-like)."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.models import VideoProject, Platform, VideoStyle
from src.core.orchestrator import generate_project
from src.core.magic_editor import edit_project
from src.video.composer import VideoComposer

app = FastAPI(
    title="Content Generator API",
    description="Professional AI video creation platform — InVideo alternative with Magic Editor",
    version="0.2.0"
)


class GenerateRequest(BaseModel):
    prompt: str
    platform: Platform = Platform.YOUTUBE_SHORT
    style: VideoStyle = VideoStyle.MODERN
    duration: int = 45
    language: str = "en"


class EditRequest(BaseModel):
    command: str          # Natural language edit, e.g. "Make scene 2 more dramatic"


class GenerateResponse(BaseModel):
    project: VideoProject
    video_url: Optional[str] = None


@app.get("/")
async def root():
    return {
        "name": "Content Generator API",
        "status": "running",
        "tagline": "Text → Professional Videos with Magic Editor",
        "features": ["AI Script Generation", "Magic Editor", "Auto Captions", "Multilingual"],
        "docs": "/docs"
    }


@app.post("/generate", response_model=GenerateResponse)
async def generate_video(req: GenerateRequest):
    """Main endpoint: Turn prompt into a complete editable video project."""
    if len(req.prompt) < 8:
        raise HTTPException(400, "Prompt too short")
    
    project = generate_project(
        req.prompt,
        platform=req.platform,
        style=req.style,
        duration=req.duration,
        language=req.language
    )
    return {"project": project}


@app.post("/edit", response_model=VideoProject)
async def magic_edit(project: VideoProject, edit: EditRequest):
    """Magic Editor — Edit any video using natural language (the InVideo killer feature)."""
    result = edit_project(project, edit.command)
    return result["project"]


@app.post("/render")
async def render_video(project: VideoProject, add_captions: bool = True):
    """Render final video with captions."""
    composer = VideoComposer()
    path = composer.compose(project, add_captions=add_captions)
    return {"status": "success", "output_path": path}


@app.get("/health")
async def health():
    return {"status": "healthy", "version": "0.2.0"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
