# aoc2026

Solutions for [Advent of Code 2026](https://adventofcode.com/2026), written in Python.

## Setup

Requires [Nix](https://nixos.org/) with flakes, or Python >= 3.13 and [uv](https://docs.astral.sh/uv/).

With Nix (and optionally [direnv](https://direnv.net/)):

```sh
nix develop   # or: direnv allow
```

The dev shell provides Python 3.13 and uv. It runs `uv sync` and activates `.venv` on entry.

Without Nix:

```sh
uv sync
source .venv/bin/activate
```

## Downloading puzzle input

Create a `.env` file with your AoC session cookie:

```
AOC_SESSION=<your session cookie>
```

Then run:

```sh
python -m aoc2026.helpers.download_input
```

Enter a day (1-12). The input is saved to `inputs/dayNN.txt`. The `inputs/` directory is gitignored.

## Tests

```sh
pytest
```
