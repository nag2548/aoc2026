from pathlib import Path


def read_input_as_string(day: int) -> str:
    """Read the input for a given day as a string."""
    input_file = Path(__file__).resolve().parents[3] / "inputs" / f"day{day:02d}.txt"
    return input_file.read_text(encoding="utf-8")
