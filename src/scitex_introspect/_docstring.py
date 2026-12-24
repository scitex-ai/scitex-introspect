#!/usr/bin/env python3
# Timestamp: 2025-01-20
# File: /home/ywatanabe/proj/scitex-code/src/scitex/introspect/_docstring.py

"""Docstring extraction and parsing utilities."""

from __future__ import annotations

import inspect
from typing import Literal

from ._resolve import get_type_info, resolve_object


def _parse_docstring(docstring: str) -> dict:
    """Parse a docstring in NumPy style into sections."""
    sections = {
        "summary": "",
        "description": "",
        "parameters": "",
        "returns": "",
        "examples": "",
        "notes": "",
    }

    if not docstring:
        return sections

    section_names = {
        "parameter": "parameters",
        "return": "returns",
        "example": "examples",
        "note": "notes",
        "raise": "raises",
        "see also": "see_also",
    }
    lines = docstring.split("\n")

    def section_at(index: int) -> str | None:
        """The section whose title is on this line, underlined on the next one."""
        underline = lines[index + 1].strip() if index + 1 < len(lines) else ""
        if len(underline) < 3 or underline.strip("-="):
            return None
        title = lines[index].strip().lower()
        singular = title[:-1] if title.endswith("s") else title
        return section_names.get(singular)

    current = "summary"
    content: dict[str, list[str]] = {current: []}
    index = 0
    while index < len(lines):
        section = section_at(index)
        if section:
            current = section
            content.setdefault(current, [])
            index += 2
            continue
        if current == "summary" and not lines[index].strip():
            if content["summary"]:
                current = "description"
                content[current] = []
        else:
            content[current].append(lines[index])
        index += 1

    for name, section_lines in content.items():
        separator = " " if name == "summary" else "\n"
        sections[name] = separator.join(section_lines).strip()

    return sections


def get_docstring(
    dotted_path: str,
    format: Literal["raw", "parsed", "summary"] = "raw",
) -> dict:
    """
    Get the docstring of a Python object.

    Parameters
    ----------
    dotted_path : str
        Dotted path to the object
    format : str
        'raw' - Return full docstring as-is
        'parsed' - Parse NumPy style into sections
        'summary' - Return only first line/paragraph

    Returns
    -------
    dict
        docstring: str
        sections: dict (if format='parsed')
        type_info: dict
    """
    obj, error = resolve_object(dotted_path)
    if error:
        return {"success": False, "error": error}

    type_info = get_type_info(obj)
    docstring = inspect.getdoc(obj) or ""

    if format == "summary":
        lines = docstring.split("\n\n")
        summary = lines[0].strip() if lines else ""
        return {
            "success": True,
            "docstring": summary,
            "type_info": type_info,
        }

    if format == "parsed":
        sections = _parse_docstring(docstring)
        return {
            "success": True,
            "docstring": docstring,
            "sections": sections,
            "type_info": type_info,
        }

    return {
        "success": True,
        "docstring": docstring,
        "type_info": type_info,
    }
