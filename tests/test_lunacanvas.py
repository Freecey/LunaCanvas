"""Unit tests for LunaCanvas."""

import os
import pytest
from unittest.mock import patch, MagicMock

# Import modules to test
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.style_presets import get_style, list_styles, get_style_keywords, STYLES
from src.prompt_builder import build_prompt, enhance_prompt, validate_prompt
from src.cover_formats import get_format_spec, resize_image, generate_all_formats


class TestStylePresets:
    """Tests for style_presets module."""

    def test_list_styles_returns_list(self):
        """Test that list_styles returns a list."""
        styles = list_styles()
        assert isinstance(styles, list)
        assert len(styles) > 0

    def test_get_style_ambient(self):
        """Test getting ambient style."""
        style = get_style("ambient")
        assert style is not None
        assert "keywords" in style
        assert "color_palette" in style

    def test_get_style_nonexistent(self):
        """Test getting a nonexistent style returns None."""
        style = get_style("nonexistent_style")
        assert style is None

    def test_get_style_keywords(self):
        """Test getting keywords for a style."""
        keywords = get_style_keywords("electronic")
        assert isinstance(keywords, list)
        assert len(keywords) > 0
        assert "neon" in keywords

    def test_styles_defined(self):
        """Test that all expected styles are defined."""
        expected_styles = ["ambient", "electronic", "orchestral", "lo-fi", "synthwave"]
        for style_name in expected_styles:
            assert style_name in STYLES or get_style(style_name) is not None


class TestPromptBuilder:
    """Tests for prompt_builder module."""

    def test_build_prompt_basic(self):
        """Test basic prompt building."""
        prompt = build_prompt(title="Test Song")
        assert "Test Song" in prompt
        assert len(prompt) > 0

    def test_build_prompt_with_mood(self):
        """Test prompt building with mood."""
        prompt = build_prompt(title="Test Song", mood="ethereal")
        assert "ethereal" in prompt.lower() or "Mood" in prompt

    def test_build_prompt_with_colors(self):
        """Test prompt building with colors."""
        prompt = build_prompt(
            title="Blue Moon",
            colors=["blue", "silver"]
        )
        assert "blue" in prompt.lower()
        assert "silver" in prompt.lower()

    def test_build_prompt_with_style(self):
        """Test prompt building with style."""
        prompt = build_prompt(
            title="Neon Dreams",
            style="synthwave"
        )
        assert len(prompt) > 0

    def test_enhance_prompt(self):
        """Test prompt enhancement."""
        base = "Album cover for test"
        enhanced = enhance_prompt(base, ["dramatic lighting", "vibrant colors"])
        assert "dramatic lighting" in enhanced
        assert "vibrant colors" in enhanced

    def test_validate_prompt_valid(self):
        """Test validating a valid prompt."""
        is_valid, error = validate_prompt("A valid prompt")
        assert is_valid is True
        assert error == ""

    def test_validate_prompt_empty(self):
        """Test validating an empty prompt."""
        is_valid, error = validate_prompt("")
        assert is_valid is False
        assert "empty" in error.lower()

    def test_validate_prompt_too_long(self):
        """Test validating a too-long prompt."""
        long_prompt = "x" * 2001
        is_valid, error = validate_prompt(long_prompt)
        assert is_valid is False
        assert "long" in error.lower()


class TestCoverFormats:
    """Tests for cover_formats module."""

    def test_get_format_spec_spotify(self):
        """Test getting Spotify format spec."""
        spec = get_format_spec("spotify")
        assert spec is not None
        assert spec["width"] == 3000
        assert spec["height"] == 3000

    def test_get_format_spec_youtube(self):
        """Test getting YouTube format spec."""
        spec = get_format_spec("youtube")
        assert spec is not None
        assert spec["width"] == 1280
        assert spec["height"] == 720

    def test_get_format_spec_nonexistent(self):
        """Test getting nonexistent platform returns None."""
        spec = get_format_spec("nonexistent")
        assert spec is None

    def test_resize_image_creates_file(self, tmp_path):
        """Test that resize_image creates a file."""
        # Create a simple test image (1x1 pixel PNG)
        from PIL import Image
        test_image_path = tmp_path / "test.png"
        img = Image.new("RGB", (100, 100), color="red")
        img.save(test_image_path)

        output_path = tmp_path / "output.png"

        success = resize_image(
            str(test_image_path),
            str(output_path),
            50,
            50
        )

        assert success is True
        assert output_path.exists()

    def test_resize_image_invalid_input(self, tmp_path):
        """Test resize with invalid input."""
        result = resize_image(
            "nonexistent.png",
            str(tmp_path / "output.png"),
            100,
            100
        )
        assert result is False


class TestArtworkGenerator:
    """Tests for artwork_generator module."""

    def test_generate_artwork_no_api_key(self):
        """Test that missing API key raises error."""
        from src.artwork_generator import generate_artwork

        with patch.dict(os.environ, {}, clear=True):
            with pytest.raises(ValueError, match="API key not found"):
                generate_artwork(
                    prompt="test prompt",
                    output_path="/tmp/test.png",
                    api_key=None
                )

    def test_generate_artwork_success(self):
        """Test successful artwork generation with mocked API."""
        from src.artwork_generator import generate_artwork

        with patch.dict(os.environ, {"MINIMAX_API_KEY": "test_key"}, clear=False):
            with patch("subprocess.run") as mock_run:
                # Mock curl responses
                mock_run.side_effect = [
                    MagicMock(returncode=0, stdout=json.dumps({
                        "status": 0,
                        "data": {"url": "https://example.com/image.png"}
                    })),
                    MagicMock(returncode=0),
                ]

                with patch("os.path.exists", return_value=True):
                    with patch("os.path.getsize", return_value=1000):
                        result = generate_artwork(
                            prompt="test prompt",
                            output_path="/tmp/test.png",
                        )
                        assert result is True

    def test_check_api_connection_no_key(self):
        """Test API connection check without key."""
        from src.artwork_generator import check_api_connection

        with patch.dict(os.environ, {}, clear=True):
            result = check_api_connection()
            assert result is False


# Add json import for test
import json


if __name__ == "__main__":
    pytest.main([__file__, "-v"])