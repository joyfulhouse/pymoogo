"""Check the version exposed to consumers of the installed package."""

from importlib.metadata import version

import pytest

import pymoogo


@pytest.mark.unit
def test_runtime_version_matches_distribution() -> None:
    assert pymoogo.__version__ == version("pymoogo")
