import json
from pathlib import Path

CAUSE = ""

DEFAULTS = {"player": "New player", "level": 1}
SETTINGS_PATH = Path("settings.json")


def load_settings(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


print(load_settings(SETTINGS_PATH))
