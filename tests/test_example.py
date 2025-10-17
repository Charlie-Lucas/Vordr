"""
Tests for the example module.

This is a placeholder test file to demonstrate the testing structure.
"""
import pytest


def test_example():
    """Test example function - placeholder."""
    assert True


def test_another_example():
    """Test another function - placeholder."""
    result = 1 + 1
    assert result == 2


class TestExampleClass:
    """Test class for grouped tests."""

    def test_method_one(self):
        """Test method one - placeholder."""
        assert "hello" == "hello"

    def test_method_two(self):
        """Test method two - placeholder."""
        assert [1, 2, 3] == [1, 2, 3]


@pytest.mark.parametrize("input,expected", [
    (1, 2),
    (2, 4),
    (3, 6),
])
def test_parameterized(input, expected):
    """Test with parameters - placeholder."""
    assert input * 2 == expected


@pytest.fixture
def example_fixture():
    """Example fixture for tests."""
    return {"key": "value"}


def test_with_fixture(example_fixture):
    """Test using fixture - placeholder."""
    assert example_fixture["key"] == "value"
