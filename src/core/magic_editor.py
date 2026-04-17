"""
Magic Editor — The killer feature of InVideo-style platforms.
Allows users to edit videos using natural language:
  "Make scene 2 more dramatic"
  "Change the voice to a confident Indian female"
  "Add slow zoom to the last scene"
  "Make it shorter and more energetic"
"""

from typing import Dict, Any, List, Optional
from pydantic import BaseModel
from langgraph.graph import StateGraph, END

from .models import VideoProject, Scene


class EditCommand(BaseModel):
    """Parsed user edit instruction."""
    action: str          # regenerate_scene, change_voice, change_style, add_effect, shorten, etc.
    target_scene: Optional[int] = None
    new_value: Optional[str] = None
    instruction: str


class EditorState(BaseModel):
    project: VideoProject
    user_command: str
    parsed_command: Optional[EditCommand] = None
    changes_made: List[str] = []
    needs_regeneration: bool = False


def parse_command(state: EditorState) -> EditorState:
    """Use LLM to understand what the user wants (simplified version)."""
    cmd = state.user_command.lower()
    
    # Simple rule-based parser (replace with real LLM in production)
    if "scene" in cmd and any(x in cmd for x in ["change", "make", "more", "less", "dramatic", "energetic", "slow"]):
        # Try to extract scene number
        scene_num = None
        for i in range(1, 20):
            if f"scene {i}" in cmd or f"scene{i}" in cmd:
                scene_num = i
                break
        
        action = "regenerate_scene"
        if "more dramatic" in cmd or "cinematic" in cmd:
            action = "make_dramatic"
        elif "energetic" in cmd or "fast" in cmd:
            action = "make_energetic"
        elif "slow zoom" in cmd or "zoom" in cmd:
            action = "add_camera_movement"
        
        state.parsed_command = EditCommand(
            action=action,
            target_scene=scene_num,
            instruction=state.user_command
        )
    elif "voice" in cmd or "narration" in cmd or "accent" in cmd:
        state.parsed_command = EditCommand(
            action="change_voice",
            instruction=state.user_command
        )
    elif "shorter" in cmd or "longer" in cmd or "cut" in cmd:
        state.parsed_command = EditCommand(
            action="adjust_length",
            instruction=state.user_command
        )
    else:
        state.parsed_command = EditCommand(
            action="regenerate_scene",
            instruction=state.user_command
        )
    
    return state


def apply_edit(state: EditorState) -> EditorState:
    """Apply the edit to the project timeline."""
    if not state.parsed_command:
        return state
    
    cmd = state.parsed_command
    project = state.project
    changes = []
    
    if cmd.target_scene:
        # Find and modify specific scene
        for scene in project.scenes:
            if scene.scene_number == cmd.target_scene:
                if "dramatic" in cmd.instruction.lower() or cmd.action == "make_dramatic":
                    scene.visual_prompt = scene.visual_prompt + ", dramatic cinematic lighting, intense mood, high contrast"
                    scene.camera_movement = "slow dramatic push in"
                    changes.append(f"Scene {cmd.target_scene}: Made more dramatic")
                elif "energetic" in cmd.instruction.lower():
                    scene.camera_movement = "dynamic handheld, fast cuts"
                    changes.append(f"Scene {cmd.target_scene}: Made more energetic")
                elif "zoom" in cmd.instruction.lower():
                    scene.camera_movement = "slow zoom in"
                    changes.append(f"Scene {cmd.target_scene}: Added slow zoom")
                break
    else:
        # Global changes
        if "voice" in cmd.instruction.lower():
            if "female" in cmd.instruction.lower() and "indian" in cmd.instruction.lower():
                project.voice = "confident_indian_female"
            elif "male" in cmd.instruction.lower():
                project.voice = "deep_male"
            changes.append(f"Voice changed to: {project.voice}")
        
        if "shorter" in cmd.instruction.lower():
            # Remove last scene or reduce durations
            if len(project.scenes) > 3:
                project.scenes = project.scenes[:-1]
                changes.append("Shortened video by removing last scene")
    
    state.changes_made = changes
    state.needs_regeneration = True
    state.project = project
    return state


def build_magic_editor():
    """Build the LangGraph Magic Editor agent."""
    workflow = StateGraph(EditorState)
    
    workflow.add_node("parse_command", parse_command)
    workflow.add_node("apply_edit", apply_edit)
    
    workflow.set_entry_point("parse_command")
    workflow.add_edge("parse_command", "apply_edit")
    workflow.add_edge("apply_edit", END)
    
    return workflow.compile()


# Public API
def edit_project(project: VideoProject, user_command: str) -> Dict[str, Any]:
    """
    Magic Editor entry point.
    Example usage:
        updated = edit_project(project, "Make scene 2 more dramatic with slow zoom")
    """
    editor = build_magic_editor()
    initial_state = EditorState(project=project, user_command=user_command)
    result = editor.invoke(initial_state)
    
    return {
        "project": result["project"],
        "changes": result.get("changes_made", []),
        "needs_regeneration": result.get("needs_regeneration", False)
    }
