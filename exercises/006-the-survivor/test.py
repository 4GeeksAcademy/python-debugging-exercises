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


def codes_after(days, today=10):
    """Create one coupon for each day and return the codes that are left."""
    coupons = [{"code": f"C{number}", "expires": day} for number, day in enumerate(days, start=1)]
    result = get_function("remove_expired")(coupons, today)
    assert result is not None, "remove_expired returned None. Did you forget the return statement?"
    return [coupon["code"] for coupon in result]


@pytest.mark.it("remove_expired should remove expired coupons that are together")
def test_together():
    result = codes_after([15, 3, 4, 10])
    assert result == ["C1", "C4"], f"Expected ['C1', 'C4'], but these are left: {result}"


@pytest.mark.it("remove_expired should remove all of them if all have expired")
def test_all_expired():
    result = codes_after([1, 2, 3, 4, 5])
    assert result == [], f"All of them have expired, but these are left: {result}"


@pytest.mark.it("remove_expired should keep the valid coupons, in the same order")
def test_keep_valid():
    assert codes_after([30, 10, 20]) == ["C1", "C2", "C3"], "A coupon is valid until the day that it expires"

@pytest.mark.it("CAUSE should explain in one sentence why the program failed")
def test_cause():
    cause = getattr(load_app(), "CAUSE", "")
    assert len(str(cause).split()) >= 5, "Write the cause in the variable CAUSE, in one complete sentence"
