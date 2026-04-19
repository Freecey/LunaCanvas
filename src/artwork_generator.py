"""Artwork generator for LunaCanvas using MiniMax API.

Generates album covers and music visuals via curl calls to the
MiniMax Image Generation API.
"""

import os
import json
import subprocess
from typing import Optional
from pathlib import Path


def generate_artwork(
    prompt: str,
    output_path: str,
    size: str = "1024x1024",
    api_key: Optional[str] = None,
) -> bool:
    """Generate artwork using MiniMax API via curl.

    Args:
        prompt: Text prompt for image generation
        output_path: Path to save the generated image
        size: Image dimensions (e.g., "1024x1024", "16:9")
        api_key: MiniMax API key (defaults to MINIMAX_API_KEY env var)

    Returns:
        True if generation successful, False otherwise

    Note:
        Requires MINIMAX_API_KEY environment variable or api_key parameter.
        Uses curl to make API requests.
    """
    # Get API key from parameter or environment
    if not api_key:
        api_key = os.getenv("MINIMAX_API_KEY")

    if not api_key:
        raise ValueError(
            "MiniMax API key not found. Set MINIMAX_API_KEY environment variable "
            "or pass api_key parameter."
        )

    # Ensure output directory exists
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # Parse size parameter
    if "x" in size:
        width, height = size.split("x")
        aspect_ratio = f"{width}:{height}"
    else:
        aspect_ratio = size

    # Build curl command
    curl_cmd = [
        "curl",
        "-s",
        "-X", "POST",
        "https://api.minimax.chat/v1/image_generation",
        "-H", f"Authorization: Bearer {api_key}",
        "-H", "Content-Type: application/json",
        "-d", json.dumps({
            "model": "image-01",
            "prompt": prompt,
            "aspect_ratio": aspect_ratio,
            "response_format": "url",
        }),
    ]

    try:
        # Execute curl command
        result = subprocess.run(
            curl_cmd,
            capture_output=True,
            text=True,
            timeout=120,
        )

        if result.returncode != 0:
            print(f"Curl error: {result.stderr}")
            return False

        # Parse response
        response = json.loads(result.stdout)

        if response.get("status") != 0:
            error_msg = response.get("message", "Unknown error")
            print(f"API error: {error_msg}")
            return False

        # Get image URL from response
        image_url = response.get("data", {}).get("url")
        if not image_url:
            print("No image URL in response")
            return False

        # Download the image
        download_cmd = [
            "curl",
            "-s",
            "-o", output_path,
            image_url,
        ]

        download_result = subprocess.run(download_cmd, capture_output=True, timeout=60)

        if download_result.returncode != 0:
            print(f"Download error: {download_result.stderr}")
            return False

        # Verify file was created
        if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
            return True
        else:
            print("Image file not created or empty")
            return False

    except subprocess.TimeoutExpired:
        print("Request timed out")
        return False
    except json.JSONDecodeError as e:
        print(f"Failed to parse API response: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error: {e}")
        return False


def generate_with_retry(
    prompt: str,
    output_path: str,
    size: str = "1024x1024",
    max_retries: int = 3,
    api_key: Optional[str] = None,
) -> bool:
    """Generate artwork with automatic retry on failure.

    Args:
        prompt: Text prompt for image generation
        output_path: Path to save the generated image
        size: Image dimensions
        max_retries: Maximum number of retry attempts
        api_key: MiniMax API key

    Returns:
        True if successful after retries, False otherwise
    """
    for attempt in range(max_retries):
        if generate_artwork(prompt, output_path, size, api_key):
            return True
        if attempt < max_retries - 1:
            print(f"Retry {attempt + 2}/{max_retries}...")
    return False


def check_api_connection(api_key: Optional[str] = None) -> bool:
    """Check if MiniMax API is accessible.

    Args:
        api_key: MiniMax API key

    Returns:
        True if connection successful, False otherwise
    """
    if not api_key:
        api_key = os.getenv("MINIMAX_API_KEY")

    if not api_key:
        return False

    try:
        result = subprocess.run(
            [
                "curl",
                "-s",
                "-o", "/dev/null",
                "-w", "%{http_code}",
                "-X", "GET",
                "https://api.minimax.chat/v1/models",
                "-H", f"Authorization: Bearer {api_key}",
            ],
            capture_output=True,
            text=True,
            timeout=30,
        )
        return result.stdout.strip() in ["200", "401"]
    except Exception:
        return False