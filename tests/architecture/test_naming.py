import pkgutil
import sys

import eden

BANNED_NAMES = frozenset({"utils", "helpers", "common", "misc", "shared", "types"})
MODULE_NAMES = frozenset(
    info.name.rsplit(".", 1)[-1]
    for info in pkgutil.walk_packages(eden.__path__, f"{eden.__name__}.")
)


def test_no_module_has_a_vague_name() -> None:
    assert not MODULE_NAMES & BANNED_NAMES


def test_no_module_shadows_the_standard_library() -> None:
    assert not MODULE_NAMES & sys.stdlib_module_names
