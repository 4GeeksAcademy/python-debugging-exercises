import importlib.util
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


@pytest.mark.it("best_day should return the day with the highest sales")
def test_best_day():
    result = get_function("best_day")([120, 90, 150, 80, 95, 210, 300])
    assert result == "Sunday", f"Expected 'Sunday', but it returned {result!r}"


@pytest.mark.it("best_day should work when the best day is any other day")
@pytest.mark.parametrize("position, day", [(0, "Monday"), (1, "Tuesday"), (5, "Saturday")])
def test_other_days(position, day):
    sales = [10] * 7
    sales[position] = 99
    result = get_function("best_day")(sales)
    assert result == day, f"With sales {sales}, expected {day!r}, but it returned {result!r}"

@pytest.mark.it("CAUSE should explain in one sentence why the program failed")
def test_cause():
    cause = getattr(load_app(), "CAUSE", "")
    assert len(str(cause).split()) >= 5, "Write the cause in the variable CAUSE, in one complete sentence"
