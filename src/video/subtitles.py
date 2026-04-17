"""Professional subtitle generation using Whisper (like InVideo auto-captions)."""

import os
import tempfile
from typing import List, Dict, Any, Optional
from dataclasses import dataclass


@dataclass
class Caption:
    start: float
    end: float
    text: str


class SubtitleGenerator:
    """Generates beautiful, timed subtitles for videos."""

    def __init__(self, model_size: str = "base"):
        self.model = None
        self.model_size = model_size

    def _load_model(self):
        if self.model is None:
            import whisper
            print(f"Loading Whisper {self.model_size} model (first time only)...")
            self.model = whisper.load_model(self.model_size)
        return self.model

    def generate_from_audio(self, audio_path: str, language: str = "en") -> List[Caption]:
        """Generate word-level timed captions from audio file."""
        if not os.path.exists(audio_path):
            return []
        
        model = self._load_model()
        result = model.transcribe(audio_path, language=language, word_timestamps=True)
        
        captions = []
        for segment in result.get("segments", []):
            for word in segment.get("words", []):
                captions.append(Caption(
                    start=word["start"],
                    end=word["end"],
                    text=word["word"].strip()
                ))
        return captions

    def generate_from_narration(self, scenes: List) -> List[Caption]:
        """
        Generate captions directly from scene narration (no audio needed).
        Very useful for stock + TTS workflows.
        """
        captions = []
        current_time = 0.0
        
        for scene in scenes:
            words = scene.narration.split()
            if not words:
                continue
            
            duration = getattr(scene, 'duration', 6.0)
            time_per_word = duration / max(len(words), 1)
            
            for i, word in enumerate(words):
                start = current_time + i * time_per_word
                end = start + time_per_word
                captions.append(Caption(start=start, end=end, text=word))
            
            current_time += duration
        
        return captions

    def create_srt(self, captions: List[Caption], output_path: str) -> str:
        """Export captions as .srt subtitle file."""
        lines = []
        for idx, cap in enumerate(captions, 1):
            start = self._format_time(cap.start)
            end = self._format_time(cap.end)
            lines.append(f"{idx}\n{start} --> {end}\n{cap.text}\n")
        
        srt_content = "\n".join(lines)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(srt_content)
        return output_path

    def create_ass(self, captions: List[Caption], output_path: str, style: str = "modern") -> str:
        """Export beautiful styled subtitles (.ass) - InVideo quality."""
        styles = {
            "modern": "Style: Default,Arial,48,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,2,2,10,10,10,1",
            "bold": "Style: Default,Arial Black,52,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,3,3,2,10,10,10,1",
            "minimal": "Style: Default,Arial,44,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,0,2,2,2,10,10,10,1"
        }
        
        header = f"""[Script Info]
Title: Content Generator Subtitles
ScriptType: v4.00+

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
{styles.get(style, styles["modern"])}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
        events = []
        for cap in captions:
            start = self._format_time_ass(cap.start)
            end = self._format_time_ass(cap.end)
            # Add nice effects (shadow + outline)
            text = f"{{\\an2\\bord3\\shad2}}{cap.text}"
            events.append(f"Dialogue: 0,{start},{end},Default,,0,0,0,,{text}")
        
        content = header + "\n".join(events)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        return output_path

    @staticmethod
    def _format_time(seconds: float) -> str:
        h = int(seconds // 3600)
        m = int((seconds % 3600) // 60)
        s = int(seconds % 60)
        ms = int((seconds * 1000) % 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

    @staticmethod
    def _format_time_ass(seconds: float) -> str:
        h = int(seconds // 3600)
        m = int((seconds % 3600) // 60)
        s = int(seconds % 60)
        cs = int((seconds * 100) % 100)
        return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


# Convenience function
def generate_captions_for_project(project: "VideoProject", audio_path: Optional[str] = None) -> List[Caption]:
    gen = SubtitleGenerator()
    if audio_path and os.path.exists(audio_path):
        return gen.generate_from_audio(audio_path, project.language)
    return gen.generate_from_narration(project.scenes)
