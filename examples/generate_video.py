#!/usr/bin/env python3
"""
Simple CLI example to generate a video project using the Content Generator.
"""

import sys
import asyncio
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.orchestrator import create_mock_project
from src.core.models import Platform, VideoStyle
from src.video.composer import VideoComposer


async def main():
    if len(sys.argv) < 2:
        print("Usage: python examples/generate_video.py \"Your video idea here\"")
        print("\nExample:")
        print("  python examples/generate_video.py \"How AI is changing content creation in India\"")
        sys.exit(1)
    
    user_prompt = " ".join(sys.argv[1:])
    
    print("=" * 60)
    print("CONTENT GENERATOR - AI Video Creator")
    print("=" * 60)
    print(f"\nPrompt: {user_prompt}\n")
    
    # Step 1: Orchestrate (create structured project)
    print("[1/3] Generating script and scene plan with AI Orchestrator...")
    project = create_mock_project(
        user_prompt,
        platform=Platform.YOUTUBE_SHORT,
        style=VideoStyle.VIBRANT,
        duration=45
    )
    print(f"      → Created '{project.title}' with {len(project.scenes)} scenes")
    
    # Step 2: (Future) Generate audio + fetch/generate visuals
    print("[2/3] Preparing audio narration and visuals (TTS + Stock/GenAI)...")
    print("      → (Using mock for now. Integrate ElevenLabs + Pexels/Kling here)")
    
    # Step 3: Compose final video
    print("[3/3] Composing final video with MoviePy + FFmpeg...")
    composer = VideoComposer(output_dir="outputs")
    output = composer.compose_from_stock(project)
    
    print("\n" + "=" * 60)
    print("SUCCESS! Video generated.")
    print(f"Output: {output}")
    print("=" * 60)
    print("\nNext steps:")
    print("  - Integrate real TTS (ElevenLabs / Sarvam)")
    print("  - Add stock footage search (Pexels API)")
    print("  - Implement Magic Editor with LangGraph")
    print("  - Add beautiful React frontend")


if __name__ == "__main__":
    asyncio.run(main())
