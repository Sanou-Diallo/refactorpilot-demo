# refactorpilot-demo

Small examples to try out RefactorPilot. They are unsafe on purpose, so do not use this code for
anything else.

- `shop.py` uses `eval()` and `yaml.load()` with an unsafe loader.
- `calculator.py` used `eval()`, until RefactorPilot replaced it.

`pyproject.toml` lists the packages. Run the tests with `uv run --group test pytest`.
