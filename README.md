# json-flatten

Flatten nested JSON to CSV. Each leaf value becomes a row.

## Installation

```bash
pip install -e .
```

Or with [uv](https://github.com/astral-sh/uv):

```bash
uv pip install -e .
```

## Usage

### CLI

```bash
# Output to stdout
json-flatten data.json

# Output to file
json-flatten data.json -o output.csv

# Custom separator for nested keys (default is "_")
json-flatten data.json --sep "."
```

### As a library

```python
from json_flatten import flatten_and_explode

data = {
    "user": "alice",
    "orders": [
        {"id": 1, "items": ["a", "b"]},
        {"id": 2, "items": ["c"]}
    ]
}

rows = flatten_and_explode(data)
# [
#     {"user": "alice", "orders_id": 1, "orders_items": "a"},
#     {"user": "alice", "orders_id": 1, "orders_items": "b"},
#     {"user": "alice", "orders_id": 2, "orders_items": "c"},
# ]
```

## How it works

The flattening is recursive:
- **Dicts** are flattened with separated keys (default: underscore)
- **Lists and tuples** are exploded — each item generates its own row(s)
- **Scalars** become leaf values

The number of output rows equals the product of all array lengths in the nested structure.

Edge cases:
- Empty dict → `[{}]` (one empty row)
- Empty list/tuple → `[]` (no rows)
- Root-level scalar → `[{"value": data}]`

## License

MIT
