"""LLM Orchestrator for turning prompts into structured video projects."""

import json
from typing import Dict, Any
from .models import VideoProject, Scene, VideoStyle, Platform


SYSTEM_PROMPT = """You are an expert AI Video Director like InVideo's agent.
Given a user prompt, create a detailed structured plan for a professional video.

Output ONLY valid JSON matching this schema:
{
  "title": "Catchy Video Title",
  "scenes": [
    {
      "scene_number": 1,
      "start_time": 0.0,
      "end_time": 6.5,
      "narration": "Hook text that grabs attention...",
      "visual_prompt": "Cinematic shot of ..., 4k, professional lighting",
      "camera_movement": "slow zoom in",
      "duration": 6.5
    }
  ]
}

Rules:
- Keep total duration under requested length.
- Each scene 3-8 seconds.
- Write engaging, platform-appropriate narration.
- Create vivid visual prompts optimized for AI image/video models.
- Use natural pacing and good storytelling structure.
"""


def create_mock_project(prompt: str, platform: Platform = Platform.YOUTUBE_SHORT, 
                        style: VideoStyle = VideoStyle.MODERN, duration: int = 45) -> VideoProject:
    """Create a structured VideoProject (mock implementation - replace with real LLM call)."""
    
    # In production: Call Claude/GPT-4o/Llama via LangChain and parse JSON
    mock_response = {
        "title": f"AI Generated: {prompt[:50]}...",
        "scenes": [
            {
                "scene_number": 1,
                "start_time": 0.0,
                "end_time": 7.0,
                "narration": "In today's fast-paced world, content creation has been revolutionized by AI.",
                "visual_prompt": "Dynamic montage of diverse Indian creators using smartphones and laptops, modern office, cinematic, vibrant colors",
                "camera_movement": "slow pan right",
                "duration": 7.0
            },
            {
                "scene_number": 2,
                "start_time": 7.0,
                "end_time": 15.0,
                "narration": "With tools like InVideo and our new platform, anyone can create stunning videos in minutes.",
                "visual_prompt": "Close-up of hands typing on keyboard, beautiful video timeline on screen, professional, clean aesthetic",
                "camera_movement": "static",
                "duration": 8.0
            },
            {
                "scene_number": 3,
                "start_time": 15.0,
                "end_time": 22.0,
                "narration": "From YouTube Shorts to Instagram Reels, high-quality faceless videos are now accessible to everyone.",
                "visual_prompt": "Vertical phone screen showing viral short video, Indian influencer style, energetic, bright lighting",
                "camera_movement": "subtle zoom",
                "duration": 7.0
            },
            {
                "scene_number": 4,
                "start_time": 22.0,
                "end_time": 30.0,
                "narration": "The future of content is here. Start creating today and stand out from the crowd.",
                "visual_prompt": "Inspiring shot of Indian city skyline at golden hour transitioning to creative studio, hopeful, motivational",
                "camera_movement": "slow dolly forward",
                "duration": 8.0
            }
        ]
    }

    scenes = [Scene(**s) for s in mock_response["scenes"]]
    
    return VideoProject(
        title=mock_response["title"],
        prompt=prompt,
        platform=platform,
        style=style,
        target_duration=duration,
        language="en",
        scenes=scenes,
        status="draft"
    )


async def generate_project_with_llm(prompt: str, **kwargs) -> VideoProject:
    """Production version using real LLM (LangChain + Claude or Groq)."""
    # TODO: Implement real call using langchain
    # Example:
    # from langchain_anthropic import ChatAnthropic
    # llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")
    # result = await llm.ainvoke([SystemMessage(content=SYSTEM_PROMPT), HumanMessage(content=prompt)])
    # parsed = json.loads(result.content)
    # ...
    return create_mock_project(prompt, **kwargs)
