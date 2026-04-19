"""Cover formats generator for LunaCanvas.

Generates multiple image sizes for different music platforms
including Spotify, YouTube, Apple Music, and Bandcamp.
"""

import os
from typing import Optional
from PIL import Image


# Format specifications for each platform
FORMATS = {
    "spotify": {
        "width": 3000,
        "height": 3000,
        "description": "Spotify album cover",
        "ratio": "1:1",
    },
    "youtube": {
        "width": 1280,
        "height": 720,
        "description": "YouTube video thumbnail",
        "ratio": "16:9",
    },
    "apple": {
        "width": 3000,
        "height": 3000,
        "description": "Apple Music album cover",
        "ratio": "1:1",
    },
    "bandcamp": {
        "width": 3500,
        "height": 3500,
        "description": "Bandcamp album cover",
        "ratio": "1:1",
    },
    "thumbnail": {
        "width": 640,
        "height": 640,
        "description": "Generic thumbnail",
        "ratio": "1:1",
    },
}


def get_format_spec(platform: str) -> Optional[dict]:
    """Get specifications for a platform format.

    Args:
        platform: Platform name ('spotify', 'youtube', 'apple', 'bandcamp', 'thumbnail')

    Returns:
        Dict with width, height, description or None if platform not found
    """
    return FORMATS.get(platform.lower())


def resize_image(
    input_path: str,
    output_path: str,
    width: int,
    height: int,
    quality: int = 95,
) -> bool:
    """Resize an image to specified dimensions.

    Args:
        input_path: Path to input image
        output_path: Path to save resized image
        width: Target width in pixels
        height: Target height in pixels
        quality: JPEG quality (1-100)

    Returns:
        True if successful, False otherwise
    """
    try:
        with Image.open(input_path) as img:
            # Convert RGBA to RGB if necessary
            if img.mode == "RGBA":
                img = img.convert("RGB")

            # Resize with high quality resampling
            resized = img.resize((width, height), Image.Resampling.LANCZOS)

            # Determine format from extension
            ext = os.path.splitext(output_path)[1].lower()
            if ext in [".jpg", ".jpeg"]:
                resized.save(output_path, "JPEG", quality=quality)
            else:
                resized.save(output_path, "PNG")

            return True
    except Exception as e:
        print(f"Error resizing image: {e}")
        return False


def generate_all_formats(
    input_path: str,
    output_dir: str,
    formats: Optional[list[str]] = None,
    quality: int = 95,
) -> dict[str, str]:
    """Generate all format sizes for an image.

    Args:
        input_path: Path to source image
        output_dir: Directory to save formatted images
        formats: List of format names to generate (default: all)
        quality: JPEG quality (1-100)

    Returns:
        Dict mapping format name to output file path

    Example:
        >>> results = generate_all_formats(
        ...     "cover.png",
        ...     "./output",
        ...     ["spotify", "youtube", "bandcamp"]
        ... )
    """
    if formats is None:
        formats = list(FORMATS.keys())

    # Create output directory if needed
    os.makedirs(output_dir, exist_ok=True)

    results = {}

    for fmt in formats:
        if fmt not in FORMATS:
            continue

        spec = FORMATS[fmt]
        width = spec["width"]
        height = spec["height"]

        # Build output filename
        base_name = os.path.splitext(os.path.basename(input_path))[0]
        ext = ".png" if fmt == "thumbnail" else ".jpg"
        output_path = os.path.join(output_dir, f"{base_name}_{fmt}{ext}")

        # Resize and save
        if resize_image(input_path, output_path, width, height, quality):
            results[fmt] = output_path

    return results


def generate_format(
    input_path: str,
    platform: str,
    output_dir: str,
    quality: int = 95,
) -> Optional[str]:
    """Generate a single format for a platform.

    Args:
        input_path: Path to source image
        platform: Platform name
        output_dir: Directory to save output
        quality: JPEG quality

    Returns:
        Path to generated file or None on failure
    """
    spec = get_format_spec(platform)
    if not spec:
        return None

    os.makedirs(output_dir, exist_ok=True)

    base_name = os.path.splitext(os.path.basename(input_path))[0]
    ext = ".png" if platform == "thumbnail" else ".jpg"
    output_path = os.path.join(output_dir, f"{base_name}_{platform}{ext}")

    if resize_image(input_path, output_path, spec["width"], spec["height"], quality):
        return output_path

    return None


def list_formats() -> list[str]:
    """Get list of all supported platform names.

    Returns:
        List of format/ platform names
    """
    return list(FORMATS.keys())


def get_format_dimensions(platform: str) -> Optional[tuple[int, int]]:
    """Get dimensions for a platform format.

    Args:
        platform: Platform name

    Returns:
        Tuple of (width, height) or None if not found
    """
    spec = get_format_spec(platform)
    if spec:
        return (spec["width"], spec["height"])
    return None