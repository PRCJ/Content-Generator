"""Video composition engine using MoviePy + FFmpeg (InVideo-quality output)."""

import os
from typing import Optional, List
from moviepy import ColorClip, concatenate_videoclips, TextClip, CompositeVideoClip
from src.core.models import VideoProject
from .subtitles import generate_captions_for_project


class VideoComposer:
    """Professional video composer with subtitles and effects."""

    def __init__(self, output_dir: str = "outputs"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def compose(
        self,
        project: VideoProject,
        audio_path: Optional[str] = None,
        add_captions: bool = True,
        caption_style: str = "modern"
    ) -> str:
        """
        Main composition method.
        In production this will pull real stock footage or AI-generated clips.
        """
        is_vertical = "short" in str(project.platform) or "reel" in str(project.platform) or "tiktok" in str(project.platform)
        size = (1080, 1920) if is_vertical else (1920, 1080)
        
        clips = []
        
        for scene in project.scenes:
            # Beautiful gradient-like colored background (placeholder for stock/gen AI)
            base_color = [
                (20 + scene.scene_number * 18) % 80,
                35 + (scene.scene_number * 7) % 40,
                70 + (scene.scene_number * 11) % 60
            ]
            
            clip = ColorClip(size=size, color=base_color, duration=scene.duration)
            
            # Add scene number + subtle text (professional touch)
            try:
                txt = TextClip(
                    f"Scene {scene.scene_number}",
                    font_size=36,
                    color="white",
                    stroke_color="black",
                    stroke_width=1
                ).with_position(("right", "bottom")).with_duration(scene.duration)
                clip = CompositeVideoClip([clip, txt])
            except:
                pass  # Text is optional
            
            clips.append(clip)
        
        final = concatenate_videoclips(clips, method="compose")
        
        # Add captions (huge value for InVideo-like experience)
        if add_captions:
            captions = generate_captions_for_project(project, audio_path)
            if captions:
                # Simple caption overlay (we can improve with ASS later)
                try:
                    cap_clips = []
                    for cap in captions:
                        cap_txt = TextClip(
                            cap.text,
                            font_size=52,
                            color="white",
                            stroke_color="black",
                            stroke_width=2
                        ).with_position(("center", 0.75)).with_start(cap.start).with_duration(cap.end - cap.start)
                        cap_clips.append(cap_txt)
                    
                    if cap_clips:
                        final = CompositeVideoClip([final] + cap_clips)
                except Exception as e:
                    print(f"Caption overlay skipped: {e}")
        
        # Add audio if available
        if audio_path and os.path.exists(audio_path):
            from moviepy import AudioFileClip
            audio = AudioFileClip(audio_path)
            final = final.with_audio(audio)
        
        # Final export
        safe_title = "".join(c if c.isalnum() or c in " _-" else "_" for c in project.title)[:45]
        output_path = os.path.join(self.output_dir, f"{safe_title}.mp4")
        
        final.write_videofile(
            output_path,
            fps=24,
            codec="libx264",
            audio_codec="aac",
            preset="medium",
            threads=4
        )
        
        return output_path

    # Backwards compatibility
    def compose_from_stock(self, project: VideoProject, **kwargs) -> str:
        return self.compose(project, **kwargs)
