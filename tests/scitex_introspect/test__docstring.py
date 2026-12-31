#!/usr/bin/env python3
# Timestamp: 2025-01-20
# File: tests/scitex/introspect/test__docstring.py

"""Tests for scitex_introspect._docstring module."""

import pytest

from scitex_introspect import get_docstring


class TestGetDocstring:
    """Tests for get_docstring function."""

    def test_get_docstring_returns_success_true(self):
        # Arrange
        target = "json.dumps"
        # Act
        result = get_docstring(target)
        # Assert
        assert result["success"] is True

    def test_get_docstring_includes_docstring_key(self):
        # Arrange
        target = "json.dumps"
        # Act
        result = get_docstring(target)
        # Assert
        assert "docstring" in result

    def test_get_docstring_returns_nonempty_text(self):
        # Arrange
        target = "json.dumps"
        # Act
        result = get_docstring(target)
        # Assert
        assert len(result["docstring"]) > 0

    def test_docstring_raw_format_reports_success(self):
        # Arrange
        target = "json.dumps"
        # Act
        result = get_docstring(target, format="raw")
        # Assert
        assert result["success"] is True

    def test_docstring_raw_format_has_docstring_key(self):
        # Arrange
        target = "json.dumps"
        # Act
        result = get_docstring(target, format="raw")
        # Assert
        assert "docstring" in result

    def test_docstring_summary_format_reports_success(self):
        # Arrange
        target = "json.dumps"
        # Act
        result = get_docstring(target, format="summary")
        # Assert
        assert result["success"] is True

    def test_docstring_summary_format_has_docstring_key(self):
        # Arrange
        target = "json.dumps"
        # Act
        result = get_docstring(target, format="summary")
        # Assert
        assert "docstring" in result

    def test_docstring_summary_is_not_longer_than_raw(self):
        # Arrange
        target = "json.dumps"
        raw_result = get_docstring(target, format="raw")
        # Act
        summary_result = get_docstring(target, format="summary")
        # Assert
        assert len(summary_result["docstring"]) <= len(raw_result["docstring"])

    def test_docstring_parsed_format_reports_success(self):
        # Arrange
        target = "json.dumps"
        # Act
        result = get_docstring(target, format="parsed")
        # Assert
        assert result["success"] is True

    def test_docstring_parsed_format_includes_sections_key(self):
        # Arrange
        target = "json.dumps"
        # Act
        result = get_docstring(target, format="parsed")
        # Assert
        assert "sections" in result

    def test_docstring_missing_target_returns_envelope_with_success_key(self):
        # Arrange
        target_without_docstring = "builtins.None"
        # Act
        result = get_docstring(target_without_docstring)
        # Assert
        assert "success" in result

    def test_docstring_invalid_path_reports_success_false(self):
        # Arrange
        invalid_target = "nonexistent.module"
        # Act
        result = get_docstring(invalid_target)
        # Assert
        assert result["success"] is False

    def test_docstring_invalid_path_includes_error_key(self):
        # Arrange
        invalid_target = "nonexistent.module"
        # Act
        result = get_docstring(invalid_target)
        # Assert
        assert "error" in result


NUMPY_STYLE = """Sum of the
prices.

A longer text.

With two paragraphs.

Parameters
----------
items : list
    What is sold.

Returns
-------
float
    The sum.

Raises
------
ValueError
    Without items.
"""


@pytest.mark.parametrize(
    "section, expected",
    [
        ("summary", "Sum of the prices."),
        ("description", "A longer text.\n\nWith two paragraphs."),
        ("parameters", "items : list\n    What is sold."),
        ("returns", "float\n    The sum."),
        ("raises", "ValueError\n    Without items."),
        ("examples", ""),
    ],
)
def test_section_of_a_numpy_docstring_is_found(section, expected):
    # Arrange
    from scitex_introspect._docstring import _parse_docstring

    # Act
    sections = _parse_docstring(NUMPY_STYLE)
    # Assert
    assert sections[section] == expected


def test_section_may_follow_the_summary_without_an_empty_line():
    # Arrange
    from scitex_introspect._docstring import _parse_docstring

    # Act
    sections = _parse_docstring("Short.\nReturns\n-------\nint")
    # Assert
    assert (sections["summary"], sections["returns"]) == ("Short.", "int")


def test_multiline_summary_discards_padding_between_lines():
    # Arrange
    from scitex_introspect._docstring import _parse_docstring

    # Act
    sections = _parse_docstring("Sum of the  \nprices.")
    # Assert
    assert sections["summary"] == "Sum of the prices."
