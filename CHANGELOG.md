# Changelog

All notable changes to `scitex-introspect` are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

- Fix `get_docstring(..., format="parsed")`: the sections of a NumPy docstring (parameters,
  returns, ...) were always empty and their text stood in the description.
- Write the skill pages "Quick Start" and "Python API", which were empty templates. `SKILL.md`
  and the README name only functions that exist, and pass dotted paths, not objects. A test runs
  every example.
- `pyproject.toml`: the linter's table holds only the linter's settings. A stray list of
  requirements stood in it; the real one is in the `dev` extra.

## [0.1.8] - 2026-10-02

- Route introspection errors through scitex-logging while keeping requested API trees on stdout.
- Repair release SIF execution with verified images and job-owned temporary paths.
- Execute the owning end-to-end workflow during release validation.


## [0.1.4]

- Initial CHANGELOG entry — see git log for prior history.
