# Puzzle Generator

This script generates PNG images from puzzle data and compiles them into a PDF.

## Setup

1. Ensure Python 3.13+ is installed.
2. Install dependencies: `pip install pillow fpdf`
3. Activate the virtual environment if needed.

## Usage

1. Place your puzzle data in `puzzles.txt` (each puzzle: 4 lines of 4 characters, separated by blank lines).
2. Run: `"C:/Saravana/My Github Repo/python-puzzle/.venv/Scripts/python.exe" puzzle_generator.py`
3. Output: PNG images in `puzzle_images/` and `puzzles.pdf`.

## Notes

- Letters are displayed as text; '.' as dots.
- PDF has ~6 puzzles per page.