import asyncio
import importlib.util
import inspect
import os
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


@pytest.mark.it("The report should be in the archive when close_day ends")
def test_report_is_saved():
    archive = []
    asyncio.run(get_function("close_day")(archive, 7))
    assert archive == ["7 guests"], f"Expected ['7 guests'] in the archive, but it has {archive}"


@pytest.mark.it("close_day should add the report without losing the previous ones")
def test_previous_reports():
    archive = ["3 guests"]
    asyncio.run(get_function("close_day")(archive, 5))
    assert archive == ["3 guests", "5 guests"], f"The archive has {archive}"


@pytest.mark.it("save_report should still be a coroutine")
def test_save_report_is_async():
    assert inspect.iscoroutinefunction(get_function("save_report")), "Don't change save_report"

@pytest.mark.it("CAUSE should explain in one sentence why the program failed")
def test_cause():
    cause = getattr(load_app(), "CAUSE", "")
    assert len(str(cause).split()) >= 5, "Write the cause in the variable CAUSE, in one complete sentence"
