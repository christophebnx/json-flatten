"""CLI interface for json-flatten."""

import csv
import json
import sys
from pathlib import Path
from typing import Optional

import typer

from json_flatten.flatten import flatten_and_explode

app = typer.Typer(
    name="json-flatten",
    help="Flatten nested JSON to CSV. Each leaf value becomes a row.",
    add_completion=False,
)


@app.command()
def main(
    input_file: Path = typer.Argument(
        ...,
        help="Path to the JSON file to flatten.",
        exists=True,
        readable=True,
    ),
    output: Optional[Path] = typer.Option(
        None,
        "--output", "-o",
        help="Output CSV file. Defaults to stdout.",
    ),
    separator: str = typer.Option(
        "_",
        "--sep", "-s",
        help="Separator for nested keys.",
    ),
) -> None:
    """Flatten a JSON file and output as CSV."""
    # Load JSON
    try:
        data = json.loads(input_file.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        typer.echo(f"Error: Invalid JSON in {input_file}: {e}", err=True)
        raise typer.Exit(1)

    # Flatten
    rows = flatten_and_explode(data, sep=separator)

    if not rows:
        typer.echo("Warning: No data to output.", err=True)
        raise typer.Exit(0)

    # Collect all keys for CSV header
    all_keys = sorted({key for row in rows for key in row.keys()})

    # Write CSV
    output_stream = open(output, "w", newline="", encoding="utf-8") if output else sys.stdout
    try:
        writer = csv.DictWriter(output_stream, fieldnames=all_keys)
        writer.writeheader()
        writer.writerows(rows)
    finally:
        if output:
            output_stream.close()

    if output:
        typer.echo(f"Written {len(rows)} rows to {output}")


if __name__ == "__main__":
    app()
