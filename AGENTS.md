# Coding Standards

All Python code in this project must follow [PEP 8](https://peps.python.org/pep-0008/).

## Naming Conventions

| Element | Convention | Example |
|---|---|---|
| Modules / files | `snake_case` | `test_greet.py` |
| Packages | `snake_case` (short, no underscores preferred) | `utils` |
| Classes | `PascalCase` | `TestGreet` |
| Functions / methods | `snake_case` | `greet()`, `get_name()` |
| Variables | `snake_case` | `user_name` |
| Constants | `UPPER_SNAKE_CASE` | `MAX_RETRIES = 3` |
| Private members | leading underscore | `_internal_helper()` |
| "Magic" / dunder | double underscores both sides | `__init__` |

- Avoid single-letter names except for counters/iterators (`i`, `j`) or very short scopes.
- Never use `l` (lowercase L), `O` (uppercase o), or `I` (uppercase i) as names — they look like digits.
- Test classes: `Test<Thing>`; test methods: `test_<behavior>`.

## Formatting

- Indent with 4 spaces — never tabs.
- Max line length: 79 characters for code (72 for docstrings/comments is acceptable).
- Surround top-level functions and classes with 2 blank lines; methods with 1.
- Use blank lines sparingly inside functions to show logical sections.

## Imports

- One import per line, grouped in this order with a blank line between groups:
  1. Standard library
  2. Third-party packages
  3. Local application imports
- Prefer absolute imports. No wildcard imports (`from x import *`).

## Whitespace & Operators

- No trailing whitespace; no spaces inside parentheses/brackets/braces.
- One space around binary operators (`=`, `==`, `+`, etc.).
- No spaces around `=` in default arguments or keyword arguments: `def greet(name="World")`.
- Commas followed by one space: `foo(a, b, c)`.

## Strings & Documentation

- Use `f-strings` for formatting.
- Every public module, class, and function should have a docstring (PEP 257 style).
- Comments should explain *why*, not restate *what*.

## Code Structure

- Guard executable code with `if __name__ == "__main__":`.
- Functions should be small and do one thing.
- Compare booleans with `is`/`is not` or truthiness — never `== True`.
- Use `is None` / `is not None` for None checks.
- Prefer `with` statements for files and resources.

## Testing

- Use `unittest` (or `pytest` if already in use in the module).
- Test files named `test_<module>.py`.
- Run tests before committing: `python3 -m unittest discover -v`
