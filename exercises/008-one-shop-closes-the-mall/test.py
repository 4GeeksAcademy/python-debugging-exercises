import asyncio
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


def report(shops):
    build_report = get_function("build_report")
    try:
        return list(asyncio.run(build_report(shops)))
    except TimeoutError:
        pytest.fail("One slow shop still stops the whole report")


@pytest.mark.it("The slow shop should not lose the answers of the others")
def test_slow_shop():
    result = report([("Books", 10, 0.01), ("Toys", 20, 2), ("Shoes", 30, 0.01)])
    assert result == ["Books: 10", "Toys: no answer", "Shoes: 30"], f"It returned {result}"


@pytest.mark.it("Each shop without an answer should leave one warning with its name")
def test_warning(caplog):
    report([("Books", 10, 0.01), ("Garden", 20, 2), ("Music", 30, 2)])
    warnings = [record.getMessage() for record in caplog.records if record.levelname == "WARNING"]
    assert len(warnings) >= 2, f"Expected 2 warnings, but there are {len(warnings)}. Use logger.warning"
    for name in ("Garden", "Music"):
        assert any(name in message for message in warnings), f"No warning has the name {name}"
    assert not any("Books" in message for message in warnings), "Books did answer: it needs no warning"


@pytest.mark.it("Only the timeout should be caught: other errors must still be visible")
def test_other_errors():
    app = load_app()

    async def broken_call(name, sales, delay):
        raise ValueError("The sales are not a number")

    app.call_shop = broken_call
    try:
        result = asyncio.run(app.ask_shop("Books", "?", 0.01))
    except ValueError:
        return
    pytest.fail(f"ask_shop hid a ValueError and returned {result!r}. Catch only TimeoutError")

@pytest.mark.it("CAUSE should explain in one sentence why the program failed")
def test_cause():
    cause = getattr(load_app(), "CAUSE", "")
    assert len(str(cause).split()) >= 5, "Write the cause in the variable CAUSE, in one complete sentence"
