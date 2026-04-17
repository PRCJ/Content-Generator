"""LLM Orchestrator — Turns user prompts into structured VideoProjects (InVideo-style AI Director)."""

import os
from typing import List, Optional
from pydantic import BaseModel, Field

from .models import VideoProject, Scene, VideoStyle, Platform


# Structured output schema for LLM
class ScenePlan(BaseModel):
    scene_number: int
    start_time: float
    duration: float = Field(..., ge=2.0, le=12.0)
    narration: str = Field(..., min_length=10)
    visual_prompt: str = Field(..., min_length=15, description="Highly detailed visual description for image/video AI")
    camera_movement: str = "static"


class VideoPlan(BaseModel):
    title: str = Field(..., min_length=5)
    scenes: List[ScenePlan]


SYSTEM_PROMPT = """You are a world-class AI Video Director at a top platform like InVideo.

Your job is to turn any idea into a professional, engaging video plan.

Requirements:
- Create a catchy, platform-optimized title
- Break the video into 4-8 logical scenes (3-8 seconds each)
- Write natural, spoken narration that sounds human and persuasive
- Create extremely detailed visual prompts (include style, lighting, camera, mood)
- Make it suitable for the requested platform and style

Always respond with valid structured JSON only."""


def create_mock_project(
    prompt: str,
    platform: Platform = Platform.YOUTUBE_SHORT,
    style: VideoStyle = VideoStyle.MODERN,
    duration: int = 45,
    language: str = "en"
) -> VideoProject:
    """High-quality mock (used when no LLM API key is available)."""
    
    # Smart mock based on prompt keywords for better demo
    is_india = any(kw in prompt.lower() for kw in ["india", "indian", "hindi", "startup", "delhi", "mumbai"])
    
    base_scenes = [
        {
            "scene_number": 1,
            "start_time": 0.0,
            "duration": 6.5,
            "narration": f"Imagine this: {prompt[:70]}... This is the future of content.",
            "visual_prompt": "Cinematic opening shot, dramatic lighting, professional, high-end commercial style",
            "camera_movement": "slow dolly in"
        },
        {
            "scene_number": 2,
            "start_time": 6.5,
            "duration": 7.5,
            "narration": "With powerful AI tools, anyone can now create studio-quality videos in minutes instead of days.",
            "visual_prompt": "Modern creative professional at laptop, sleek minimalist office, soft natural light, premium feel",
            "camera_movement": "slow pan right"
        },
        {
            "scene_number": 3,
            "start_time": 14.0,
            "duration": 8.0,
            "narration": "From YouTube Shorts and Instagram Reels to full marketing campaigns — the possibilities are endless.",
            "visual_prompt": "Vibrant vertical phone footage, young diverse creators, energetic and colorful, social media style",
            "camera_movement": "subtle zoom"
        },
        {
            "scene_number": 4,
            "start_time": 22.0,
            "duration": 7.0,
            "narration": "This is more than just video generation. It's your creative superpower.",
            "visual_prompt": "Inspiring golden hour shot of creative studio, team collaborating, aspirational and motivational",
            "camera_movement": "slow crane up"
        }
    ]
    
    if is_india:
        base_scenes[0]["visual_prompt"] = "Beautiful shot of diverse Indian creators and entrepreneurs in a modern Mumbai or Bengaluru office, warm golden light, proud and ambitious"
        base_scenes[2]["visual_prompt"] = "Indian YouTuber shooting vertical content on smartphone, Hinglish energy, vibrant colors, authentic creator culture"

    scenes = []
    total = 0.0
    for s in base_scenes:
        scenes.append(Scene(
            scene_number=s["scene_number"],
            start_time=s["start_time"],
            end_time=s["start_time"] + s["duration"],
            narration=s["narration"],
            visual_prompt=s["visual_prompt"],
            camera_movement=s["camera_movement"],
            duration=s["duration"]
        ))
        total += s["duration"]

    return VideoProject(
        title=f"{prompt[:45].strip().title()} | AI Video",
        prompt=prompt,
        platform=platform,
        style=style,
        target_duration=int(total),
        language=language,
        scenes=scenes,
        status="draft"
    )


def generate_project(prompt: str, **kwargs) -> VideoProject:
    """
    Main entry point. Uses real LLM if OPENAI_API_KEY or ANTHROPIC_API_KEY is set.
    Otherwise falls back to excellent mock.
    """
    api_key = os.getenv("OPENAI_API_KEY") or os.getenv("ANTHROPIC_API_KEY") or os.getenv("GROQ_API_KEY")
    
    if not api_key:
        return create_mock_project(prompt, **kwargs)
    
    # Real LLM path (LangChain structured output)
    try:
        from langchain_openai import ChatOpenAI
        from langchain_core.prompts import ChatPromptTemplate
        from langchain_core.output_parsers import PydanticOutputParser
        
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7, max_tokens=2000)
        parser = PydanticOutputParser(pydantic_object=VideoPlan)
        
        prompt_template = ChatPromptTemplate.from_messages([
            ("system", SYSTEM_PROMPT + "\n\n{format_instructions}"),
            ("human", "Create a professional video plan for this idea:\n\n{prompt}\n\nPlatform: {platform}\nStyle: {style}\nTarget duration: ~{duration} seconds")
        ])
        
        chain = prompt_template | llm | parser
        
        plan: VideoPlan = chain.invoke({
            "prompt": prompt,
            "platform": kwargs.get("platform", "youtube_short"),
            "style": kwargs.get("style", "modern"),
            "duration": kwargs.get("duration", 45),
            "format_instructions": parser.get_format_instructions()
        })
        
        scenes = []
        current_time = 0.0
        for sp in plan.scenes:
            scenes.append(Scene(
                scene_number=sp.scene_number,
                start_time=current_time,
                end_time=current_time + sp.duration,
                narration=sp.narration,
                visual_prompt=sp.visual_prompt,
                camera_movement=sp.camera_movement,
                duration=sp.duration
            ))
            current_time += sp.duration
        
        return VideoProject(
            title=plan.title,
            prompt=prompt,
            platform=kwargs.get("platform", Platform.YOUTUBE_SHORT),
            style=kwargs.get("style", VideoStyle.MODERN),
            target_duration=int(current_time),
            language=kwargs.get("language", "en"),
            scenes=scenes,
            status="draft"
        )
        
    except Exception as e:
        print(f"LLM generation failed ({e}). Using high-quality mock instead.")
        return create_mock_project(prompt, **kwargs)
