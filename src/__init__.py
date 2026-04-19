"""LunaCanvas - AI-powered album artwork generator.

A tool for creating stunning album covers and music visuals
using AI generation via MiniMax API.
"""

__version__ = "1.0.0"
__author__ = "Luna"
__project__ = "LunaCanvas"

from .artwork_generator import generate_artwork
from .style_presets import get_style, list_styles, get_style_keywords
from .prompt_builder import build_prompt, enhance_prompt
from .cover_formats import generate_all_formats, get_format_spec

__all__ = [
    "generate_artwork",
    "get_style",
    "list_styles",
    "get_style_keywords",
    "build_prompt",
    "enhance_prompt",
    "generate_all_formats",
    "get_format_spec",
]