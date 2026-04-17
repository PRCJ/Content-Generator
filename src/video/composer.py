"""Video composition engine using MoviePy + FFmpeg."""

import os
from typing import Optional
from moviepy import ColorClip, concatenate_videoclips
from src.core.models import VideoProject


class VideoComposer:
    """Composes final video from scenes, audio, and effects."""

    def __init__(self, output_dir: str = "outputs"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def compose_from_stock(
        self, 
        project: VideoProject, 
        stock_clips_dir: str = "assets/stock",
        audio_path: Optional[str] = None
    ) -> str:
        """
        Simple composition using placeholder colored clips.
        In production: Replace with real stock footage or generated clips + proper text.
        """
        clips = []
        
        for scene in project.scenes:
            # Vertical for shorts/reels, horizontal otherwise
            is_vertical = "short" in str(project.platform) or "reel" in str(project.platform)
            size = (1080, 1920) if is_vertical else (1920, 1080)
            
            color_clip = ColorClip(
                size=size,
                color=(25 + (scene.scene_number * 15) % 50, 30, 60 + scene.scene_number * 10),
                duration=scene.duration
            )
            clips.append(color_clip)
        
        if not clips:
            raise ValueError("No scenes to compose")
        
        final_video = concatenate_videoclips(clips, method="compose")
        
        output_path = os.path.join(self.output_dir, f"{project.title[:40].replace(' ', '_')}.mp4")
        final_video.write_videofile(
            output_path,
            fps=24,
            codec="libx264",
            audio_codec="aac",
            preset="medium"
        )
        
        return output_path
