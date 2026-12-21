"""Open the Sokoban game (index.html) in your browser."""

import webbrowser
from pathlib import Path

if __name__ == "__main__":
    webbrowser.open((Path(__file__).resolve().parent / "index.html").as_uri())
