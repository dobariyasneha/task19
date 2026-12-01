# ci-demo-project

Python project with a GitHub Actions pipeline that gates every pull request.

| Gate | Tool | Command |
|------|------|---------|
| Lint + format | ruff | `uv run ruff check .` / `uv run ruff format --check .` |
| Types | pyright (strict) | `uv run pyright` |
| Tests + coverage (>=90%) | pytest, pytest-cov | `uv run pytest` |
| Vulnerability scan | pip-audit | see `audit` job in ci.yml |
| Profiling | cProfile | `uv run python scripts/profile_entry.py` |

## Run everything locally
```
uv sync
uv run ruff check . && uv run ruff format --check .
uv run pyright
uv run pytest
uv run python scripts/profile_entry.py
```

Workflow file: `.github/workflows/ci.yml`. Make each job a required status
check in GitHub: Settings > Branches > Branch protection rules.
CI demo
