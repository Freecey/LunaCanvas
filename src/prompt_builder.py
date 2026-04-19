"""Prompt builder for LunaCanvas.

Constructs detailed prompts from album/song metadata including
title, mood, genre, colors, and style preferences.
"""

from typing import Optional
from .style_presets import get_style_keywords, get_style_color_palette


def build_prompt(
    title: str,
    mood: Optional[str] = None,
    genre: Optional[str] = None,
    colors: Optional[list[str]] = None,
    style: Optional[str] = None,
) -> str:
    """Build a detailed prompt from song metadata.

    Args:
        title: Song or album title
        mood: Emotional mood (e.g., 'ethereal', 'dark', 'cheerful')
        genre: Music genre (e.g., 'ambient', 'electronic', 'orchestral')
        colors: List of dominant colors (e.g., ['blue', 'purple'])
        style: Visual style preset name

    Returns:
        Detailed prompt string for AI image generation

    Example:
        >>> prompt = build_prompt(
        ...     title="Moonlit Dreams",
        ...     mood="ethereal",
        ...     genre="ambient",
        ...     colors=["blue", "purple"],
        ...     style="ambient"
        ... )
    """
    parts = []

    # Base description from title
    if title:
        title_clean = title.strip()
        parts.append(f'Album artwork for "{title_clean}"')

    # Mood influence
    if mood:
        mood_desc = _get_mood_description(mood)
        parts.append(f"Mood: {mood_desc}")

    # Style keywords
    if style:
        style_keywords = get_style_keywords(style)
        if style_keywords:
            keywords_str = ", ".join(style_keywords[:5])
            parts.append(f"Style: {keywords_str}")

    # Genre influence
    if genre:
        genre_desc = _get_genre_influence(genre)
        parts.append(f"Genre influence: {genre_desc}")

    # Color palette
    if colors:
        colors_str = ", ".join(c.strip() for c in colors if c.strip())
        parts.append(f"Color palette: {colors_str}")
    elif style:
        # Use style default colors if no specific colors provided
        style_colors = get_style_color_palette(style)
        if style_colors:
            colors_str = ", ".join(style_colors[:4])
            parts.append(f"Color palette: {colors_str}")

    # Art direction
    art_direction = [
        "high quality album cover",
        "professional music visual",
        "detailed digital art",
        "no text or typography",
        "centered composition",
    ]
    parts.append(", ".join(art_direction))

    return " | ".join(parts)


def enhance_prompt(base_prompt: str, modifiers: list[str]) -> str:
    """Enhance a base prompt with additional modifiers.

    Args:
        base_prompt: Base prompt string to enhance
        modifiers: List of modifier strings to add

    Returns:
        Enhanced prompt string
    """
    if not modifiers:
        return base_prompt

    modifiers_str = ", ".join(modifiers)
    return f"{base_prompt}, {modifiers_str}"


def _get_mood_description(mood: str) -> str:
    """Get visual description for a mood."""
    mood_map = {
        "ethereal": "floating, celestial, otherworldly atmosphere",
        "dark": "mysterious, intense, shadowy",
        "cheerful": "bright, uplifting, radiant",
        "melancholic": "sad, nostalgic, reflective",
        "epic": "grandiose, heroic, powerful",
        "calm": "peaceful, serene, tranquil",
        "aggressive": "fierce, intense, burning",
        "dreamy": "surreal, floating, ethereal",
        "mysterious": "enigmatic, hidden, cryptic",
        "romantic": "soft, intimate, warm",
    }
    return mood_map.get(mood.lower(), f"mood: {mood}")


def _get_genre_influence(genre: str) -> str:
    """Get visual influence description for a genre."""
    genre_map = {
        "ambient": "ambient, atmospheric, spacey textures",
        "electronic": "electronic, synth, digital futurism",
        "orchestral": "orchestral, cinematic, dramatic classical",
        "lo-fi": "lo-fi, vintage, cassette aesthetic",
        "synthwave": "synthwave, 80s retro, neon sunset",
        "rock": "rock energy, powerful, raw",
        "jazz": "jazz, sophisticated, smoky",
        "classical": "classical, elegant, timeless",
        "hip-hop": "hip-hop, urban, street culture",
        "folk": "folk, organic, nature-inspired",
    }
    return genre_map.get(genre.lower(), f"genre: {genre}")


def validate_prompt(prompt: str) -> tuple[bool, str]:
    """Validate a prompt for generation.

    Args:
        prompt: Prompt string to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if not prompt or len(prompt.strip()) == 0:
        return False, "Prompt cannot be empty"

    if len(prompt) > 2000:
        return False, "Prompt too long (max 2000 characters)"

    return True, ""