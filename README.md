# json-test

Transform `data/input.json` (several relational-style tables) into one flat record per student with pandas. Output format is checked against `data/answer.json`.

## Requirements

- Python >= 3.13
- [uv](https://docs.astral.sh/uv/)

## Run

From the project root:

```bash
uv sync
uv run src
```

It prints the first transformed record and `True`/a success message if it matches `data/answer.json`.
