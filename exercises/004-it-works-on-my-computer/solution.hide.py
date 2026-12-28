import json
from pathlib import Path

CAUSE = "The path starts at the folder where you run the program, not at the folder of app.py"

DEFAULTS = {"player": "New player", "level": 1}
SETTINGS_PATH = Path(__file__).parent / "settings.json"


def load_settings(path):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return DEFAULTS


print(load_settings(SETTINGS_PATH))
