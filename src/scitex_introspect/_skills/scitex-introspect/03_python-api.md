---
description: |
  [TOPIC] Python API
  [DETAILS] All public functions of scitex-introspect with their arguments and
  the keys of the dicts that they return.
tags: [scitex-introspect-python-api]
---

# Python API

```python
import scitex_introspect as ix
```

Apart from `list_api`, `resolve_object` and `get_type_info`, each function takes
a dotted path as text (`"json.dumps"`), not the object, and returns a dict:
`success` is `True` and the keys below are there, or `success` is `False` and
`error` says why.

## Like IPython

| Call | Keys of the result |
|------|--------------------|
| `q(path, include_defaults=True, include_annotations=True)` | `signature`, `parameters`, `return_annotation` |
| `qq(path, max_lines=None, include_decorators=True)` | `source`, `file`, `line_start`, `line_count` |
| `dir(path, filter="public", kind=None, include_inherited=False)` | `members` (each `name`, `kind`, `summary`), `count` |

`filter` is `"all"`, `"public"`, `"private"` or `"dunder"`; `kind` is
`"functions"`, `"classes"`, `"data"` or `"modules"`.

`list_api(module, max_depth=5, docstring=False, root_only=False, ...)` takes a
module or its name and returns a DataFrame with the columns `Type` (`M` module,
`C` class, `F` function), `Name`, `Docstring` and `Depth`.

## Documentation and examples

| Call | Keys of the result |
|------|--------------------|
| `get_docstring(path, format="raw")` | `docstring`; with `format="parsed"` also `sections`; `"summary"` gives the first paragraph |
| `get_exports(path)` | `exports`, `has_all` (whether the module has an `__all__`), `count` |
| `find_examples(path, search_paths=None, max_results=10)` | `examples` (each `file`, `line`, `context`), `count` |

`sections` reads docstrings in NumPy style. `find_examples` looks for the name in
the `.py` files of `search_paths`; without it, in the folders `tests` and
`examples` next to the package.

```python
import scitex_introspect as ix

sections = ix.get_docstring("scitex_introspect.get_docstring", format="parsed")["sections"]
print(sections["summary"])
print(sections["parameters"])

print(ix.get_exports("json")["exports"])
print(ix.find_examples("json.dumps", search_paths=["."])["count"])
```

## Classes and types

| Call | Keys of the result |
|------|--------------------|
| `get_class_hierarchy(path, include_builtins=False, max_depth=10)` | `mro`, `subclasses` (only those already imported) |
| `get_mro(path, include_builtins=False)` | `mro`, a list of names |
| `get_type_hints_detailed(path, include_extras=True)` | `hints`, `return_hint`, `hint_count` |
| `get_class_annotations(path)` | `class_vars`, `methods` |

```python
import scitex_introspect as ix

print(ix.get_mro("json.JSONDecodeError", include_builtins=True)["mro"])
print(ix.get_class_hierarchy("json.JSONDecoder")["subclass_count"])
print(ix.get_type_hints_detailed("scitex_introspect.get_mro")["hints"])
print(ix.get_class_annotations("json.JSONDecoder")["methods"])
```

## Imports and calls

These read the source without running it, so they need a module in Python.

| Call | Keys of the result |
|------|--------------------|
| `get_imports(path, categorize=True)` | `imports`, `categories` (`stdlib`, `third_party`, `local`) |
| `get_dependencies(path, recursive=False, max_depth=3)` | the same, and `dependencies`, a list of modules |
| `get_call_graph(path, max_depth=2, timeout_seconds=10, internal_only=True)` | for a function `calls` and `called_by`, for a module `graph` |
| `get_function_calls(path, include_methods=True, include_builtins=False)` | `calls`, a list of names |

```python
import scitex_introspect as ix

print(ix.get_imports("json.decoder")["categories"])
print(ix.get_dependencies("json.decoder")["dependencies"])
print(ix.get_function_calls("json.dumps")["calls"])
print(ix.get_call_graph("json.decoder")["graph"].keys())
```

## Helpers

- `resolve_object(path)`: the pair `(object, None)` or `(None, error)`.
- `get_type_info(obj)`: a dict with `type`, `kind`, `module` and `qualname`; it
  takes the object itself.

```python
import scitex_introspect as ix

obj, error = ix.resolve_object("json.dumps")
print(ix.get_type_info(obj)["kind"])      # function
```
