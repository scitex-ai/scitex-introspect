---
name: scitex-introspect
description: IPython-style introspection for any Python package, by dotted path. `q("json.dumps")` mirrors `json.dumps?` (signature with type hints). `qq(path)` mirrors `??` (full source). `dir(path)` lists members with kind and summary. `list_api(module)` walks the module tree and returns the public API as a DataFrame. `get_docstring(path)`, `get_exports(path)` (`__all__`), `find_examples(path)` (uses in tests/ and examples/). Advanced: `get_class_hierarchy`, `get_mro`, `get_type_hints_detailed`, `get_class_annotations`, `get_imports`, `get_dependencies`, `get_call_graph`, `get_function_calls`. Use whenever an agent needs to understand an unknown package's public surface, find usage examples without grepping, or inspect a class hierarchy without reading the source files.
primary_interface: python
interfaces:
  python: 3
  cli: 0
  mcp: 1
  skills: 2
  hook: 0
  http: 0
canonical-location: scitex-introspect/src/scitex_introspect/_skills/scitex-introspect/SKILL.md
tags: [scitex-introspect, scitex-package, introspection, api-discovery, ipython]
---

> **Interfaces:** Python ⭐⭐⭐ (primary) · CLI — · MCP ⭐ · Skills ⭐⭐ · Hook — · HTTP —

# scitex-introspect

IPython-like introspection for any Python package, programmatic. The functions
take a dotted path as text, not the object, and return a dict with `success`.

## Quick reference

```python
import scitex_introspect as ix

ix.q("json.dumps")               # like `json.dumps?`: signature, parameters
ix.qq("json.dumps")              # like `json.dumps??`: source, file, line
ix.dir("json")                   # members with kind and summary
ix.list_api("json")              # the public API as a DataFrame
```

## Documentation and examples

```python
import scitex_introspect as ix

ix.get_docstring("json.dumps")   # format="parsed" gives sections
ix.get_exports("json")           # the names in __all__
ix.find_examples("json.dumps", search_paths=["."])   # default: tests/, examples/
```

## Classes, imports, calls

```python
import scitex_introspect as ix

ix.get_class_hierarchy("json.JSONDecoder")          # MRO and known subclasses
ix.get_type_hints_detailed("scitex_introspect.q")   # resolved type hints
ix.get_imports("json.decoder")                      # stdlib / third_party / local
ix.get_dependencies("json.decoder")                 # imported modules
ix.get_call_graph("json.decoder")                   # which function calls which
```

## When to use

- ✅ Agent-mode exploration of an unfamiliar package
- ✅ Programmatic generation of API docs / cheatsheets
- ✅ Finding existing usage of a function before refactoring
- ❌ Performance-sensitive paths — introspection is reflective and slow

## See also

- `scitex-dev` — developer tools and audits for SciTeX packages

## Sub-skills

### Core (01–09)
- [01_installation.md](01_installation.md) — install + import sanity check
- [02_quick-start.md](02_quick-start.md) — 30-second tour
- [03_python-api.md](03_python-api.md) — Python API surface
