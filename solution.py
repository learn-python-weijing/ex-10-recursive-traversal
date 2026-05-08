# Exercise 10 — Recursive Data Traversal


def flatten_nested(nested):
    """Recursively flatten a deeply nested list.
    Example: flatten_nested([1, [2, [3, 4]], 5]) -> [1, 2, 3, 4, 5]
    """
    pass


def count_nodes(tree):
    """Count all nodes in a tree represented as a dict.
    Each node looks like: {"value": x, "children": [...]}
    Example:
        tree = {"value": 1, "children": [
            {"value": 2, "children": []},
            {"value": 3, "children": [
                {"value": 4, "children": []}
            ]}
        ]}
        count_nodes(tree) -> 4
    """
    pass


def deep_get(d, keys):
    """Navigate a nested dictionary using a list of keys.
    Return None if any key is missing.
    Example:
        data = {"a": {"b": {"c": 42}}}
        deep_get(data, ["a", "b", "c"]) -> 42
        deep_get(data, ["a", "x"])      -> None
    """
    pass


def sum_nested(data):
    """Return the sum of all numbers in a deeply nested list.
    Example: sum_nested([1, [2, [3]], 4]) -> 10
    """
    pass
