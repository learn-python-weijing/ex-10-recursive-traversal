# Exercise 10 — Recursive Data Traversal

## What you'll learn
- Using recursion on tree-like and nested data structures
- Traversing nested dictionaries and lists
- Writing clean base cases for complex structures

## Your task

Implement each function in `solution.py`.

## How to run the tests

```bash
pytest
```

## Background

Some data is naturally **nested** — like a folder inside a folder, or a comment with replies that have their own replies. Recursion is the natural tool for this.

```python
# Example: A nested dictionary
org = {
    "name": "CEO",
    "reports": [
        {"name": "CTO", "reports": [{"name": "Engineer", "reports": []}]},
        {"name": "CFO", "reports": []},
    ]
}
```

## Hints
- Ask: "What's the simplest version of this problem?" — that's your base case
- Then ask: "If I could solve a smaller version, how would I use it here?" — that's your recursive case
- Use `isinstance(x, list)` and `isinstance(x, dict)` to check types
