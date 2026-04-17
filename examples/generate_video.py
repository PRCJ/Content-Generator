#!/usr/bin/env python3
"""
Content Generator — Full Demo
Demonstrates the complete InVideo-like workflow:
1. Prompt → Professional Video Plan (Orchestrator)
2. Magic Editor — Edit with natural language
3. Final video with auto-captions
"""

import sys
import asyncio
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.orchestrator import generate_project
from src.core.models import Platform, VideoStyle
from src.core.magic_editor import edit_project
from src.video.composer import VideoComposer


async def main():
    if len(sys.argv) < 2:
        prompt = "How Indian creators are building million-dollar businesses with AI in 2026"
    else:
        prompt = " ".join(sys.argv[1:])
    
    print("\n" + "="*65)
    print("   CONTENT GENERATOR — AI Video Platform (InVideo Alternative)")
    print("="*65)
    print(f"\n🎯 Prompt: {prompt}\n")
    
    # === STEP 1: Generate structured video plan ===
    print("📝 [1/4] AI Orchestrator creating professional video plan...")
    project = generate_project(
        prompt,
        platform=Platform.YOUTUBE_SHORT,
        style=VideoStyle.VIBRANT,
        duration=45,
        language="en"
    )
    print(f"    ✓ Title: {project.title}")
    print(f"    ✓ {len(project.scenes)} scenes • ~{project.target_duration}s")
    
    # === STEP 2: Demonstrate Magic Editor (the killer feature) ===
    print("\n✨ [2/4] Magic Editor — Applying natural language edits...")
    
    # Example edit commands (like InVideo Magic Box)
    edits = [
        "Make scene 2 more dramatic with slow zoom",
        "Change the voice to a confident Indian female",
    ]
    
    for edit_cmd in edits:
        result = edit_project(project, edit_cmd)
        project = result["project"]
        if result["changes"]:
            print(f"    → {result['changes'][0]}")
    
    # === STEP 3: Compose final video with captions ===
    print("\n🎬 [3/4] Composing final video + auto-generated captions...")
    composer = VideoComposer(output_dir="outputs")
    output_path = composer.compose(project, add_captions=True)
    
    print(f"\n✅ [4/4] SUCCESS!")
    print("="*65)
    print(f"📁 Output: {output_path}")
    print("\nFeatures demonstrated:")
    print("  • Intelligent scene planning with visual prompts")
    print("  • Magic Editor (natural language video editing)")
    print("  • Professional auto-captions (InVideo style)")
    print("  • Platform-optimized output (YouTube Shorts)")
    
    print("\nNext level features to add:")
    print("  - Real ElevenLabs/Sarvam TTS voiceover")
    print("  - Pexels + AI image/video generation")
    print("  - Full Magic Box chat interface")
    print("="*65 + "\n")


if __name__ == "__main__":
    asyncio.run(main())
