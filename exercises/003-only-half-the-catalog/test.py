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


@pytest.mark.it("A product without a discount should cost its normal price")
def test_without_discount():
    result = get_function("final_price")({"name": "Pen", "price": 1.5})
    assert result == 1.5, f"Expected 1.5, but it returned {result!r}"


@pytest.mark.it("A product with a discount should cost less")
def test_with_discount():
    result = get_function("final_price")({"name": "Notebook", "price": 10, "discount": 20})
    assert result == 8, f"Expected 8, but it returned {result!r}"


@pytest.mark.it("A product without a price should still raise KeyError")
@pytest.mark.parametrize("product", [{"name": "Lamp"}, {"name": "Lamp", "discount": 10}])
def test_without_price(product):
    final_price = get_function("final_price")
    try:
        result = final_price(product)
    except KeyError:
        return
    pytest.fail(f"A product without a price is a mistake, but final_price returned {result!r}")

@pytest.mark.it("CAUSE should explain in one sentence why the program failed")
def test_cause():
    cause = getattr(load_app(), "CAUSE", "")
    assert len(str(cause).split()) >= 5, "Write the cause in the variable CAUSE, in one complete sentence"
