import os
from pathlib import Path

import requests
from dotenv import load_dotenv


def download():
    """Download and save the Advent of Code input for a chosen day."""
    load_dotenv()
    session = os.getenv("AOC_SESSION")

    day_string = input("Enter day number to download input for: ")
    if not day_string.isdigit() or not 1 <= int(day_string) <= 12:
        raise ValueError("Day must be an integer between 1 and 12.")
    day = int(day_string)

    puzzle_input = requests.get(
        f"https://adventofcode.com/2026/day/{day}/input",
        cookies={"session": session},
        timeout=30,
    ).text

    inputs_folder = Path(__file__).resolve().parents[3] / "inputs"
    inputs_folder.mkdir(parents=True, exist_ok=True)

    inputs_folder.joinpath(f"day{day:02d}.txt").write_text(
        puzzle_input, encoding="utf-8"
    )
    print(
        f"Input for day {day} downloaded and saved to {inputs_folder.joinpath(f'day{day:02d}.txt')}"
    )


if __name__ == "__main__":
    download()
