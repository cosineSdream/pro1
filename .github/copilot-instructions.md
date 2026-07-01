# Project Instructions

Python project using pytest for testing and ruff for linting/formatting.

## Testing conventions
- Use `pytest`. Run the suite with `pytest` (or `python -m pytest`) from the project root.
- Place tests under `tests/`, mirroring the package structure. Name files `test_*.py`, functions `test_*`.
- Prefer plain `assert` statements over `unittest`-style assertions.
- Use fixtures for shared setup; parametrize with `@pytest.mark.parametrize` for multiple cases.
- Cover the happy path, edge cases, and error conditions. For every bug fix, add a regression test that fails before the fix.
- Do not skip, xfail, or delete tests to make the suite pass. If a test is genuinely wrong, explain why before changing it.

## Code style
- Format and lint with `ruff`: `ruff format .` and `ruff check --fix .`.
- Follow existing type-hint conventions in the file you're editing. Add hints to new/changed code, not to code you didn't touch.
- Keep changes minimal and targeted to the request.

## Verification
- After changing code, run `ruff check .` and the relevant tests before reporting done.
- Report the exact commands run and their pass/fail result.
