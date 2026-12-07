"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import envlense


def test_version_is_set() -> None:
    assert envlense.__version__
