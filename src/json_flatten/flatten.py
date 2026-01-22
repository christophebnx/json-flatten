"""Core flatten logic — recursive, no dependencies."""

from typing import Any


def flatten_json(data: Any, parent_key: str = "", sep: str = ".") -> list[dict[str, Any]]:
    """
    Flatten a nested JSON structure and explode arrays.
    
    Each leaf value becomes a row. Arrays are exploded so that
    each item generates its own row(s).
    
    Args:
        data: The JSON data (dict, list, or scalar).
        parent_key: Prefix for nested keys (used in recursion).
        sep: Separator for nested key names.
    
    Returns:
        A list of flat dictionaries, one per leaf item.
    
    Example:
        >>> flatten_json({"user": "alice", "tags": ["a", "b"]})
        [{"user": "alice", "tags": "a"}, {"user": "alice", "tags": "b"}]
    """
    if isinstance(data, dict):
        # Recurse into each key, then combine results
        result = [{}]
        for key, value in data.items():
            new_key = f"{parent_key}{sep}{key}" if parent_key else key
            flattened = flatten_json(value, new_key, sep)
            # Cartesian product: each existing row × each new row
            result = [
                {**existing, **new}
                for existing in result
                for new in flattened
            ]
        return result if result != [{}] else [{}]
    
    elif isinstance(data, list):
        if not data:
            # Empty list: return single row with None
            return [{parent_key: None}] if parent_key else [{}]
        # Explode: flatten each item, collect all rows
        rows = []
        for item in data:
            rows.extend(flatten_json(item, parent_key, sep))
        return rows
    
    else:
        # Scalar value (str, int, float, bool, None)
        return [{parent_key: data}] if parent_key else [{}]
