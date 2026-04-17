"""Core data models for the Content Generator platform."""

from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from enum import Enum


class VideoStyle(str, Enum):
    CINEMATIC = "cinematic"
    MODERN = "modern"
    MINIMAL = "minimal"
    VIBRANT = "vibrant"
    PROFESSIONAL = "professional"
    FUN = "fun"


class Platform(str, Enum):
    YOUTUBE = "youtube"
    YOUTUBE_SHORT = "youtube_short"
    INSTAGRAM_REEL = "instagram_reel"
    TIKTOK = "tiktok"
    LINKEDIN = "linkedin"


class Scene(BaseModel):
    """A single scene in the video."""
    scene_number: int
    start_time: float
    end_time: float
    narration: str = Field(..., description="Voiceover text for this scene")
    visual_prompt: str = Field(..., description="Detailed prompt for image/video generation")
    camera_movement: str = "static"
    duration: float = Field(..., ge=1.0, le=15.0)


class VideoProject(BaseModel):
    """Complete video generation project."""
    id: Optional[str] = None
    title: str
    prompt: str
    platform: Platform = Platform.YOUTUBE_SHORT
    style: VideoStyle = VideoStyle.MODERN
    target_duration: int = 60  # seconds
    language: str = "en"
    voice: str = "default"
    scenes: List[Scene] = []
    status: Literal["draft", "generating", "completed", "failed"] = "draft"
    output_path: Optional[str] = None

    class Config:
        use_enum_values = True
