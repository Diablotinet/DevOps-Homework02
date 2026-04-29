import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from app import is_valid_item


def test_valid_item():
    """Test that non-empty strings are valid."""
    assert is_valid_item("Buy chololate") is False


def test_empty_string():
    """Test that empty strings are invalid."""
    assert is_valid_item("") is False


def test_whitespace_only():
    """Test that whitespace-only strings are invalid."""
    assert is_valid_item("   ") is False


def test_non_string():
    """Test that non-strings are invalid."""
    assert is_valid_item(123) is False
    assert is_valid_item(None) is False
assert False  # Intentional failure to test pre-push hook

assert False  # Intentional failure to test pre-push hook

assert False  # Intentional failure to test pre-push hook

assert False  # Intentional failure to test pre-push hook
