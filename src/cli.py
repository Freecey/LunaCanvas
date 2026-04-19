"""LunaCanvas CLI - Rich-formatted command line interface.

Provides commands for generating album artwork, listing styles,
checking formats, batch processing, and previewing prompts.
"""

import os
import sys
import json
import click
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn

# Import LunaCanvas modules
from .artwork_generator import generate_artwork, check_api_connection
from .style_presets import list_styles, get_style, STYLES
from .prompt_builder import build_prompt, validate_prompt
from .cover_formats import (
    generate_all_formats,
    get_format_spec,
    list_formats,
    get_format_dimensions,
)


console = Console()


@click.group()
@click.version_option(version="1.0.0", prog_name="LunaCanvas")
def cli():
    """🎨 LunaCanvas - AI-powered album artwork generator for Cey's music projects.

    Create stunning album covers and music visuals using AI generation.
    """
    pass


@cli.command()
@click.argument("title", nargs=-1, required=True)
@click.option("--mood", "-m", default="ethereal", help="Mood (ethereal, dark, cheerful, etc.)")
@click.option("--genre", "-g", default="ambient", help="Music genre (ambient, electronic, etc.)")
@click.option("--colors", "-c", default=None, help="Comma-separated colors (e.g., blue,purple)")
@click.option("--style", "-s", default="ambient", help="Art style preset")
@click.option("--output", "-o", default=None, help="Output file path")
@click.option("--size", "-z", default="1024x1024", help="Image size (e.g., 1024x1024)")
def generate(title, mood, genre, colors, style, output, size):
    """Generate an album cover artwork.

    Examples:
        lunacanvas generate "Moonlit Dreams" --mood ethereal --colors blue,purple
        lunacanvas generate "Battle Theme" --style orchestral --colors gold,black
    """
    # Combine title parts
    title_str = " ".join(title)

    # Parse colors
    color_list = None
    if colors:
        color_list = [c.strip() for c in colors.split(",")]

    # Build prompt
    prompt = build_prompt(
        title=title_str,
        mood=mood,
        genre=genre,
        colors=color_list,
        style=style,
    )

    # Validate
    is_valid, error = validate_prompt(prompt)
    if not is_valid:
        console.print(f"[red]❌ Error: {error}[/red]")
        sys.exit(1)

    # Determine output path
    if not output:
        safe_title = "".join(c if c.isalnum() else "_" for c in title_str)
        output = f"output/{safe_title}_cover.png"

    console.print(f"\n[bold cyan]🎨 Generating artwork for:[/bold cyan] {title_str}")
    console.print(f"[dim]Prompt: {prompt[:100]}...[/dim]\n")

    # Check API connection
    if not check_api_connection():
        console.print("[yellow]⚠️ Warning: Could not verify API connection[/yellow]")
        console.print("[dim]Make sure MINIMAX_API_KEY is set[/dim]\n")

    # Generate artwork
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        task = progress.add_task("Generating...", total=None)

        success = generate_artwork(
            prompt=prompt,
            output_path=output,
            size=size,
        )

        progress.update(task, completed=True)

    if success:
        console.print(f"[green]✅ Artwork saved to: {output}[/green]")
    else:
        console.print("[red]❌ Generation failed[/red]")
        sys.exit(1)


@cli.command()
@click.option("--verbose", "-v", is_flag=True, help="Show detailed style info")
def styles(verbose):
    """List all available art styles.

    Examples:
        lunacanvas styles
        lunacanvas styles --verbose
    """
    available_styles = list_styles()

    if verbose:
        table = Table(title="🎭 Available Art Styles")
        table.add_column("Style", style="cyan")
        table.add_column("Description", style="white")
        table.add_column("Keywords", style="dim")

        for style_name in available_styles:
            style_info = get_style(style_name)
            if style_info:
                keywords = ", ".join(style_info.get("keywords", [])[:4])
                table.add_row(style_name, style_info.get("description", ""), keywords)

        console.print(table)
    else:
        console.print("\n[bold]🎭 Available Styles:[/bold]\n")
        for style_name in available_styles:
            console.print(f"  ✦ [cyan]{style_name}[/cyan]")
        console.print()


@cli.command()
@click.option("--platform", "-p", default=None, help="Specific platform format")
def formats(platform):
    """Show format specifications for music platforms.

    Examples:
        lunacanvas formats
        lunacanvas formats --platform spotify
    """
    if platform:
        spec = get_format_spec(platform)
        if spec:
            console.print(f"\n[bold cyan]📐 {platform.upper()}[/bold cyan]")
            console.print(f"  Dimensions: {spec['width']}x{spec['height']}")
            console.print(f"  Ratio: {spec['ratio']}")
            console.print(f"  Description: {spec['description']}\n")
        else:
            console.print(f"[red]❌ Unknown platform: {platform}[/red]")
            console.print("[dim]Available: spotify, youtube, apple, bandcamp, thumbnail[/dim]")
    else:
        table = Table(title="📐 Supported Platform Formats")
        table.add_column("Platform", style="cyan")
        table.add_column("Dimensions", style="white")
        table.add_column("Ratio", style="dim")

        for fmt in list_formats():
            spec = get_format_spec(fmt)
            if spec:
                dims = f"{spec['width']}x{spec['height']}"
                table.add_row(fmt, dims, spec["ratio"])

        console.print(table)


@cli.command()
@click.option("--csv", required=True, help="CSV file with columns: title,mood,genre,colors,style")
@click.option("--output-dir", default="output", help="Output directory")
@click.option("--source-dir", default=None, help="Directory with source images to resize")
def batch(csv, output_dir, source_dir):
    """Batch generate artwork from CSV file.

    CSV format: title,mood,genre,colors,style

    Examples:
        lunacanvas batch --csv tracks.csv
    """
    if not os.path.exists(csv):
        console.print(f"[red]❌ CSV file not found: {csv}[/red]")
        sys.exit(1)

    console.print(f"\n[bold]📋 Batch processing: {csv}[/bold]\n")

    # Parse CSV (simple implementation)
    with open(csv, "r", encoding="utf-8") as f:
        lines = f.readlines()

    if len(lines) < 2:
        console.print("[red]❌ CSV must have header and at least one data row[/red]")
        sys.exit(1)

    # Parse header
    header = lines[0].strip().split(",")
    console.print(f"[dim]Columns: {', '.join(header)}[/dim]\n")

    # Process rows
    results = []
    for i, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue

        values = line.strip().split(",")
        if len(values) < len(header):
            console.print(f"[yellow]⚠️ Line {i}: Not enough columns[/yellow]")
            continue

        row_data = dict(zip(header, [v.strip() for v in values]))

        title = row_data.get("title", f"Track_{i-1}")
        mood = row_data.get("mood", "ethereal")
        genre = row_data.get("genre", "ambient")
        colors = row_data.get("colors", "").split("|") if row_data.get("colors") else None
        style = row_data.get("style", "ambient")

        console.print(f"Processing: {title}")

        # Build prompt
        prompt = build_prompt(
            title=title,
            mood=mood,
            genre=genre,
            colors=colors,
            style=style,
        )

        # Generate or just show prompt based on source_dir
        safe_title = "".join(c if c.isalnum() else "_" for c in title)
        output_path = f"{output_dir}/{safe_title}_cover.png"

        if source_dir:
            # For resizing existing images (batch format conversion)
            source_path = os.path.join(source_dir, f"{safe_title}.png")
            if os.path.exists(source_path):
                formats_result = generate_all_formats(source_path, output_dir)
                results.append((title, "formats_generated", formats_result))
            else:
                console.print(f"  [yellow]⚠️ Source not found: {source_path}[/yellow]")
        else:
            # Generate new artwork
            success = generate_artwork(prompt, output_path)
            results.append((title, "success" if success else "failed", output_path))

    # Summary
    console.print("\n[bold]📊 Batch Summary:[/bold]")
    success_count = sum(1 for _, status, _ in results if status == "success")
    console.print(f"  Processed: {len(results)}")
    console.print(f"  [green]Success: {success_count}[/green]")
    console.print(f"  [red]Failed: {len(results) - success_count}[/red]\n")


@cli.command()
@click.argument("title", nargs=-1, required=True)
@click.option("--mood", "-m", default="ethereal", help="Mood")
@click.option("--genre", "-g", default="ambient", help="Genre")
@click.option("--colors", "-c", default=None, help="Comma-separated colors")
@click.option("--style", "-s", default="ambient", help="Style preset")
def preview(title, mood, genre, colors, style):
    """Preview the generated prompt without creating artwork.

    Examples:
        lunacanvas preview "Moonlit Dreams" --mood ethereal
    """
    title_str = " ".join(title)
    color_list = None

    if colors:
        color_list = [c.strip() for c in colors.split(",")]

    prompt = build_prompt(
        title=title_str,
        mood=mood,
        genre=genre,
        colors=color_list,
        style=style,
    )

    console.print(f"\n[bold cyan]📝 Preview for:[/bold cyan] {title_str}\n")
    console.print(prompt)
    console.print(f"\n[dim]Length: {len(prompt)} characters[/dim]\n")

    # Validate
    is_valid, error = validate_prompt(prompt)
    if is_valid:
        console.print("[green]✅ Prompt is valid[/green]")
    else:
        console.print(f"[red]❌ {error}[/red]")


if __name__ == "__main__":
    cli()