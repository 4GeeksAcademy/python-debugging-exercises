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


@pytest.mark.it("order_total should return the total of the prices of the form")
def test_total():
    result = get_function("order_total")(["12.50", "8.00", "4.25"])
    assert result == 24.75, f"Expected 24.75, but it returned {result!r}"


@pytest.mark.it("order_total should work with other orders, and with an empty one")
def test_other_orders():
    order_total = get_function("order_total")
    assert order_total(["3"]) == 3
    assert order_total([]) == 0

@pytest.mark.it("CAUSE should explain in one sentence why the program failed")
def test_cause():
    cause = getattr(load_app(), "CAUSE", "")
    assert len(str(cause).split()) >= 5, "Write the cause in the variable CAUSE, in one complete sentence"
