---
description: |
  [TOPIC] Quick Start
  [DETAILS] Signature, source, members and API tree of a function or package,
  by its dotted path.
tags: [scitex-introspect-quick-start]
---

# Quick Start

Name the target by its dotted path, as text. The package is imported for you.

```python
import scitex_introspect as ix

info = ix.q("json.dumps")                  # like json.dumps? in IPython
print(info["signature"])

print(ix.qq("json.dumps")["source"])       # like json.dumps??

for member in ix.dir("json")["members"]:
    print(member["kind"], member["name"], member["summary"])

print(ix.list_api("json", max_depth=1))    # the public API as a DataFrame
```

Nothing is raised for a path that does not exist; look at `success`:

```python
import scitex_introspect as ix

info = ix.q("json.no_such_name")
if not info["success"]:
    print(info["error"])       # Could not resolve 'json.no_such_name': ...
```

See [03_python-api.md](03_python-api.md) for all functions.
