from __future__ import annotations
from importlib import import_module


def test_examples_importable() -> None:
    for module in (
        "before",
        "1_data_behavior",
        "2_properties",
        "3_dependency_injection",
        "4_email_function",
        "5_encapsulation",
    ):
        import_module(module.replace("-", "_"))
