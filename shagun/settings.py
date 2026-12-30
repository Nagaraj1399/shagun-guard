"""Reads ~/.shagun/settings (KEY=value lines), so ids, the family code and the memory live outside the code folder."""
import os, pathlib
HOME = pathlib.Path(os.getenv("SHAGUN_HOME", pathlib.Path.home() / ".shagun"))
if (HOME / "settings").exists():
    for line in (HOME / "settings").read_text().splitlines():
        if "=" in line: k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip())
