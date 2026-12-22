"""The moving scenes of 16 command cards, as build.py packed them: style and script for index.html (no node needed)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCENES_CSS = (HERE / "packed.css").read_text(encoding="utf-8")
SCENES_SCRIPT = "<script>" + (HERE / "packed.js").read_text(encoding="utf-8").strip() + "</script>"
