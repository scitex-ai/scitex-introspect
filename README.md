# scitex-introspect

<p align="center">
  <a href="https://scitex.ai">
    <img src="docs/scitex-logo-blue-cropped.png" alt="SciTeX" width="400">
  </a>
</p>

<p align="center"><b>IPython-style introspection for any Python package — `q`, `qq`, `dir`, signatures, source.</b></p>

<p align="center">
  <a href="https://scitex-introspect.readthedocs.io/">Full Documentation</a> · <code>uv pip install scitex-introspect[all]</code>
</p>

<!-- scitex-badges:start -->
<p align="center">
  <a href="https://pypi.org/project/scitex-introspect/"><img src="https://img.shields.io/pypi/v/scitex-introspect?label=pypi" alt="pypi"></a>
  <a href="https://pypi.org/project/scitex-introspect/"><img src="https://img.shields.io/pypi/pyversions/scitex-introspect?label=python" alt="python"></a>
  <a href="https://scitex-introspect.readthedocs.io/en/latest/"><img src="https://img.shields.io/readthedocs/scitex-introspect?label=docs" alt="docs"></a>
</p>
<p align="center">
  <a href="https://github.com/scitex-ai/scitex-introspect/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/scitex-ai/scitex-introspect/ci.yml?branch=develop&label=tests" alt="tests"></a>
  <a href="https://codecov.io/gh/scitex-ai/scitex-introspect"><img src="https://img.shields.io/codecov/c/github/scitex-ai/scitex-introspect/develop?label=cov" alt="cov"></a>
</p>
<!-- scitex-badges:end -->

---

## Quick Start

Install with `pip install scitex-introspect`, then run this example to print `sqrt(x)`.

```python
from scitex_introspect import q

print(q("math.sqrt")["signature"])
```

```python
import scitex_introspect as ix

ix.q("json.dumps")     # Signature with type hints (like `json.dumps?`)
ix.qq("json.dumps")    # Full source code (like `json.dumps??`)
ix.dir("json")         # List attributes/methods
```

## Demo

```mermaid
flowchart LR
    A["scitex_introspect.q(path)"] --> B[".signature + type hints"]
    A2["scitex_introspect.qq(path)"] --> C[".source"]
    A3["scitex_introspect.dir(path)"] --> D[".members + .list_api"]
    A4["scitex_introspect.resolve_object('a.b.c')"] --> E["dotted-path lookup"]
    B & C & D & E --> F["agent / REPL output"]
```

<p align="center"><sub><b>Figure 1.</b> Entrypoints fan out to signature, source, member, and resolver helpers.</sub></p>

```python
import scitex_introspect as ix

print(ix.q("json.loads")["signature"])      # loads(s, *, cls = None, ...
print(ix.get_exports("json")["exports"])    # ['dump', 'dumps', 'load', ...
```

## Installation

```bash
uv pip install "scitex-introspect[all]"
```

Requires Python ≥ 3.9.

<details>
<summary><b>Per-extra installs</b></summary>

<br>

| Extra | Pulls in |
|---|---|
| `mcp` | the `mcp` package, for a server that uses our handlers |
| `dev` | tests + lint + dev helpers (`pytest`, `ruff`, `scitex-dev`, …) |
| `docs` | Sphinx docs build (`sphinx`, `myst-parser`, …) |

</details>

## Architecture

```
scitex_introspect/
├── _core.py              ← q / qq IPython-style entrypoints
├── _signature.py         ← inspect.signature with type hints
├── _docstring.py         ← docstring extraction
├── _source.py            ← getsource with fallback
├── _list_api.py          ← recursive module API tree
├── _members.py           ← attribute / method enumeration
├── _imports.py           ← static import-graph extraction
├── _call_graph.py        ← AST-based caller / callee analysis
├── _class_hierarchy.py   ← MRO + base-class walk
├── _examples.py          ← uses of a name in tests/ and examples/
├── _resolve.py           ← dotted-path → object resolver
├── _type_hints.py        ← typing.get_type_hints helpers
├── _mcp/                 ← handlers for an MCP server
└── _skills/              ← agent-facing skill pages
```

```mermaid
flowchart LR
    obj["any Python object"] --> q["q / qq"]
    obj --> sig["signature / docstring / source"]
    pkg["module / package"] --> members["members / dir"]
    pkg --> tree["list_api (recursive tree)"]
    file["source file"] --> stat["imports / call_graph"]
    cls["class"] --> hier["class_hierarchy"]
    sig & members & tree & stat & hier --> out["DataFrame / text"]
```

<p align="center"><sub><b>Figure 2.</b> Module data flow: objects, packages, files, and classes route to focused helpers.</sub></p>

Thin core over `inspect`, `importlib`, `ast`, and `typing` — hard runtime
deps are just `pandas` and `scitex-logging`.

## 2 Interfaces

<details open>
<summary><strong>Python API</strong></summary>

<br>

```python
import scitex_introspect as ix

# IPython-style shortcuts; the target is a dotted path
ix.q("json.dumps")          # Signature with type hints
ix.qq("json.dumps")         # Full source code
ix.dir("json")              # List attributes/methods
ix.list_api("json")         # Recursive module API tree (DataFrame)

# Detailed inspection
ix.get_docstring("json.dumps")
ix.get_exports("json")
ix.find_examples("json.dumps", search_paths=["."])
ix.get_class_hierarchy("json.JSONDecoder")
ix.get_type_hints_detailed("scitex_introspect.q")

# Static analysis
ix.get_imports("json.decoder")
ix.get_dependencies("json.decoder")
ix.get_call_graph("json.decoder")
obj, error = ix.resolve_object("json.dumps")
```

</details>

<details>
<summary><strong>MCP Server — for AI Agents</strong></summary>

<br>

Install with `pip install "scitex-introspect[mcp]"` and the package
has async handlers (`scitex_introspect._mcp`) for an MCP server; it starts
no server itself. Agents can ask "what's the signature of X?" or "show me the source of Y" without
running Python themselves.

</details>

## Status

Standalone fork of `scitex.introspect`. Thin core over stdlib `inspect` /
`importlib` / `ast` / `typing` — hard runtime deps are just `pandas` and
`scitex-logging`. The umbrella package's `scitex.introspect` import path is
preserved via a `sys.modules`-alias bridge.

## Part of SciTeX

`scitex-introspect` is part of [**SciTeX**](https://scitex.ai). Install via
the umbrella with `pip install scitex[introspect]` to use as
`scitex.introspect` (Python) or `scitex introspect ...` (CLI).

>Four Freedoms for Research
>
>0. The freedom to **run** your research anywhere — your machine, your terms.
>1. The freedom to **study** how every step works — from raw data to final manuscript.
>2. The freedom to **redistribute** your workflows, not just your papers.
>3. The freedom to **modify** any module and share improvements with the community.
>
>AGPL-3.0 — because we believe research infrastructure deserves the same freedoms as the software it runs on.

## License

AGPL-3.0-only (see [LICENSE](./LICENSE)).

---

<p align="center">
  <a href="https://scitex.ai" target="_blank"><img src="docs/scitex-icon-navy-inverted.png" alt="SciTeX" width="40"/></a>
</p>
