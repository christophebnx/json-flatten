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

# Custom separator for nested keys
json-flatten data.json --sep "_"
```

### As a library

```python
from json_flatten import flatten_json

data = {
    "user": "alice",
    "orders": [
        {"id": 1, "items": ["a", "b"]},
        {"id": 2, "items": ["c"]}
    ]
}

rows = flatten_json(data)
# [
#     {"user": "alice", "orders.id": 1, "orders.items": "a"},
#     {"user": "alice", "orders.id": 1, "orders.items": "b"},
#     {"user": "alice", "orders.id": 2, "orders.items": "c"},
# ]
```

## How it works

The flattening is recursive:
- **Dicts** are flattened with dot-separated keys
- **Arrays** are exploded — each item generates its own row(s)
- **Scalars** become leaf values

The number of output rows equals the product of all array lengths in the nested structure.

## License

MIT
