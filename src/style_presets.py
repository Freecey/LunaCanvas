"""Style presets for LunaCanvas artwork generation.

Defines predefined art styles for different music genres and moods.
Each style includes keywords and color palettes for prompt generation.
"""

import json
import os
from typing import Optional

# Path to style presets JSON
PRESETS_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "style_presets.json")


def _load_presets() -> dict:
    """Load style presets from JSON file."""
    try:
        with open(PRESETS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        # Return default presets if file not found
        return {
            "styles": [
                {
                    "name": "ambient",
                    "description": "Atmosphères floues et lumières douces",
                    "keywords": ["ethereal", "soft glow", "dreamy", "misty"],
                    "color_palette": ["#7B68EE", "#9370DB", "#4B0082"],
                },
                {
                    "name": "electronic",
                    "description": "Style futuriste avec néons",
                    "keywords": ["neon", "futuristic", "geometric", "cyber"],
                    "color_palette": ["#00FFFF", "#FF00FF", "#00FF00"],
                },
            ]
        }


def get_style(name: str) -> Optional[dict]:
    """Get a specific style by name.

    Args:
        name: Style name (e.g., 'ambient', 'electronic', 'orchestral')

    Returns:
        Style dict with keywords and color_palette, or None if not found
    """
    presets = _load_presets()
    for style in presets.get("styles", []):
        if style["name"].lower() == name.lower():
            return style
    return None


def list_styles() -> list[str]:
    """Get list of all available style names.

    Returns:
        List of style names
    """
    presets = _load_presets()
    return [style["name"] for style in presets.get("styles", [])]


def get_style_keywords(name: str) -> list[str]:
    """Get keywords for a specific style.

    Args:
        name: Style name

    Returns:
        List of keywords for the style
    """
    style = get_style(name)
    if style:
        return style.get("keywords", [])
    return []


def get_style_color_palette(name: str) -> list[str]:
    """Get color palette for a specific style.

    Args:
        name: Style name

    Returns:
        List of hex color codes
    """
    style = get_style(name)
    if style:
        return style.get("color_palette", [])
    return []


def get_moods() -> list[dict]:
    """Get list of all available moods.

    Returns:
        List of mood dicts with name and description
    """
    presets = _load_presets()
    return presets.get("moods", [])


def get_default_settings() -> dict:
    """Get default settings from presets.

    Returns:
        Dict with default output_format, default_size, etc.
    """
    presets = _load_presets()
    return presets.get("default_settings", {
        "output_format": "png",
        "default_size": "1024x1024",
        "default_style": "ambient",
        "quality": 95,
    })


# Pre-defined style configurations for direct access
STYLES = {
    "ambient": {
        "description": "Atmosphères floues et lumières douces",
        "keywords": ["ethereal", "soft glow", "dreamy", "misty", "lumineux", "mystique"],
        "colors": ["#7B68EE", "#9370DB", "#4B0082", "#E6E6FA"],
    },
    "electronic": {
        "description": "Style futuriste avec néons",
        "keywords": ["neon", "futuristic", "geometric", "cyber", "glow", "circuit"],
        "colors": ["#00FFFF", "#FF00FF", "#00FF00", "#1a1a2e"],
    },
    "orchestral": {
        "description": "Dramatisme classique avec contrastes",
        "keywords": ["dramatic", "cinematic", "classical", "powerful", "epic", "stormy"],
        "colors": ["#FFD700", "#8B0000", "#000000", "#4B0082"],
    },
    "lo-fi": {
        "description": "Esthétique VHS chaleureuse",
        "keywords": ["vintage", "warm", "grain", "nostalgic", "retro", "cassette"],
        "colors": ["#DEB887", "#A0522D", "#F4A460", "#FFDAB9"],
    },
    "synthwave": {
        "description": "Coucher de soleil numérique néon",
        "keywords": ["retro", "neon sunset", "80s", "vibrant", "pink", "grid"],
        "colors": ["#FF1493", "#00BFFF", "#FF6E00", "#4B0082"],
    },
    "organic": {
        "description": "Touches de peinture et textures naturelles",
        "keywords": ["painterly", "natural", "textured", "earthy", "watercolor"],
        "colors": ["#8FBC8F", "#556B2F", "#DAA520", "#CD853F"],
    },
    "minimalist": {
        "description": "Espaces vides et typographie forte",
        "keywords": ["clean", "typography", "bold", "sparse", "modern", "monochrome"],
        "colors": ["#FFFFFF", "#000000", "#808080", "#D3D3D3"],
    },
}