from __future__ import annotations

import importlib.util
from pathlib import Path

import functional_programming


BASE_DIR = Path(__file__).resolve().parent.parent


def load_module(filename: str):
    module_name = filename.replace("/", "_")
    spec = importlib.util.spec_from_file_location(
        module_name,
        BASE_DIR / f"{filename}.py",
    )
    module = importlib.util.module_from_spec(spec)  # type: ignore[arg-type]
    assert spec and spec.loader
    spec.loader.exec_module(module)  # type: ignore[arg-type]
    return module


def test_functional_programming_pipeline() -> None:
    result = functional_programming.transform_and_sort([3, 1, 2])

    assert result == [12, 14, 16]


def test_quick_sort_matches_builtin_sorted() -> None:
    recursion = load_module("1_recursion")
    data = [5, 3, 7, 1]

    assert recursion.quick_sort(data.copy()) == sorted(data)


def test_bubble_sort_preserves_input_immutability() -> None:
    immutability = load_module("3_immutability")
    data = [5, 2, 4]
    original = data.copy()

    result = immutability.bubble_sort(data)

    assert result == sorted(original)
    assert data == original  # original unchanged


def test_higher_order_composition_uses_injected_sort() -> None:
    higher_order = load_module("5_higher_order")
    data = [4, 1, 3]

    assert higher_order.do_operations(data, higher_order.quick_sort) == [12, 16, 18]


def test_lazy_composition_yields_incrementally() -> None:
    lazy_eval = load_module("7_lazy_eval")
    multiply_by_2 = lazy_eval.partial(lazy_eval.multiply_by_x, x=2)
    add_10 = lazy_eval.partial(lazy_eval.add_x, x=10)
    pipeline = lazy_eval.compose(multiply_by_2, add_10)

    iterator = pipeline(iter([1, 2, 3]))
    assert next(iterator) == 12
    assert next(iterator) == 14
