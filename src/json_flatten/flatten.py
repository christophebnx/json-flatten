"""Core flatten logic — recursive, no dependencies."""

from collections.abc import MutableMapping
from typing import Any, Union, List, Dict, Tuple


def flatten_and_explode(
    data: Union[Dict[str, Any], List[Any], Tuple[Any, ...], Any],
    parent_key: str = "",
    sep: str = "_"
) -> List[Dict[str, Any]]:
    """
    Recursively flattens and explodes a dictionary, list, or tuple
    into a list of flat dictionaries.

    Args:
        data (dict | list | tuple | scalar):
            The input data structure. It can be:
              - dict: possibly nested, may contain lists/tuples and/or other dicts
              - list/tuple: can contain dicts, scalars, or a mix
              - scalar: any atomic value (int, str, float, bool, None, etc.)
        parent_key (str, optional):
            Internal use during recursion. Keeps track of the hierarchical key path.
            Nested keys are prefixed with this value. Default: "" (no prefix).
        sep (str, optional):
            Separator used to join nested keys (e.g., "user_name"). Default: "_".

    Returns:
        List[Dict[str, Any]]:
            A list of flattened dictionaries. Each dictionary represents one possible
            "row" after exploding lists/tuples into cartesian combinations.

    Notes:
        - Empty dict -> returns `[{}]` (one empty row).
        - Empty list/tuple -> returns `[]` (no rows).
        - Root-level scalars are returned as `[{"value": data}]` unless a parent_key is provided.
    """
    # Root-level list/tuple: explode into multiple rows
    if isinstance(data, (list, tuple)):
        result: List[Dict[str, Any]] = []
        for elem in data:
            result.extend(flatten_and_explode(elem, parent_key=parent_key, sep=sep))
        return result

    # Mapping: flatten nested dicts and explode lists/tuples
    if isinstance(data, MutableMapping):
        parts: List[List[Dict[str, Any]]] = []
        for k, v in data.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k

            if isinstance(v, MutableMapping):
                parts.append(flatten_and_explode(v, new_key, sep=sep))

            elif isinstance(v, (list, tuple)):
                exploded: List[Dict[str, Any]] = []
                for elem in v:
                    if isinstance(elem, MutableMapping):
                        exploded.extend(flatten_and_explode(elem, new_key, sep=sep))
                    else:
                        exploded.append({new_key: elem})
                parts.append(exploded)

            else:
                parts.append([{new_key: v}])

        # Cartesian product across all parts
        rows: List[Dict[str, Any]] = [{}]
        for part in parts:
            combined: List[Dict[str, Any]] = []
            for base in rows:
                for fragment in part:
                    combined.append({**base, **fragment})
            rows = combined
        return rows

    # Root scalar: return as a dict (use "value" unless a parent_key exists)
    return [{parent_key if parent_key else "value": data}]
