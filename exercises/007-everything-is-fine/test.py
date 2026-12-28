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


@pytest.mark.it("average_rating should return the average of the stars")
def test_average():
    result = get_function("average_rating")([{"stars": 5}, {"stars": 4}])
    assert result == 4.5, f"Expected 4.5, but it returned {result!r}"


@pytest.mark.it("A restaurant without reviews should have 0")
def test_without_reviews():
    average_rating = get_function("average_rating")
    try:
        result = average_rating([])
    except ZeroDivisionError:
        pytest.fail("Without reviews it divides by zero. It should return 0")
    assert result == 0, f"Expected 0, but it returned {result!r}"


@pytest.mark.it("A review without stars should stop the program with KeyError")
def test_damaged_review():
    average_rating = get_function("average_rating")
    try:
        result = average_rating([{"stars": 5}, {"user": "Eva"}])
    except KeyError:
        return
    pytest.fail(f"A review is damaged, but average_rating returned {result!r} as if nothing had happened")

@pytest.mark.it("CAUSE should explain in one sentence why the program failed")
def test_cause():
    cause = getattr(load_app(), "CAUSE", "")
    assert len(str(cause).split()) >= 5, "Write the cause in the variable CAUSE, in one complete sentence"
