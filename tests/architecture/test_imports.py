import importlib
import pkgutil

import pytest

import eden

MODULES = sorted(
    [
        eden.__name__,
        *(info.name for info in pkgutil.walk_packages(eden.__path__, f"{eden.__name__}.")),
    ]
)


@pytest.mark.parametrize("module", MODULES)
def test_module_imports_cleanly(module: str) -> None:
    assert importlib.import_module(module).__name__ == module
