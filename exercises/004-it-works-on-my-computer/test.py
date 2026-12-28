import importlib.util
import os
import subprocess
import sys

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    try:
        spec.loader.exec_module(module)
    except Exception as error:
        pytest.fail(f"app.py stops with {type(error).__name__}: {error}")
    return module


def get_function(name):
    function = getattr(load_app(), name, None)
    assert callable(function), f"Keep a function called {name} in app.py"
    return function


@pytest.mark.it("The program should find settings.json from any folder")
def test_from_another_folder(tmp_path):
    result = subprocess.run([sys.executable, APP_PATH], cwd=tmp_path, capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, f"From another folder it stops with: {result.stderr.strip().splitlines()[-1]}"
    assert "Leo" in result.stdout, f"Expected the settings of Leo, but it printed: {result.stdout.strip()}"


@pytest.mark.it("load_settings should return DEFAULTS if the file doesn't exist")
def test_missing_file(tmp_path):
    app = load_app_from_its_folder()
    try:
        result = app.load_settings(tmp_path / "nothing.json")
    except FileNotFoundError:
        pytest.fail("load_settings stops if the file doesn't exist. It should return DEFAULTS")
    assert result == {"player": "New player", "level": 1}, f"It returned {result!r}"


@pytest.mark.it("load_settings should still stop if the content of the file is broken")
def test_broken_file(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text("{player: Leo", encoding="utf-8")
    app = load_app_from_its_folder()
    try:
        result = app.load_settings(path)
    except ValueError:
        return
    pytest.fail(f"The file is broken, but load_settings returned {result!r} as if nothing had happened")


def load_app_from_its_folder():
    """Load app.py from its own folder, so each test checks only one thing."""
    previous = os.getcwd()
    os.chdir(os.path.dirname(APP_PATH))
    try:
        return load_app()
    finally:
        os.chdir(previous)

@pytest.mark.it("CAUSE should explain in one sentence why the program failed")
def test_cause():
    cause = getattr(load_app_from_its_folder(), "CAUSE", "")
    assert len(str(cause).split()) >= 5, "Write the cause in the variable CAUSE, in one complete sentence"
