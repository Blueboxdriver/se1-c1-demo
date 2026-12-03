# Calculator — CI demo (SE-1 Homework, Question 1)

![CI](https://github.com/<YOUR-USERNAME>/se1-ci-demo/actions/workflows/ci.yml/badge.svg)

A small Python calculator package with five unit tests and a GitHub Actions
CI pipeline (`.github/workflows/ci.yml`) that builds, lints and tests every push
and pull request to `main`.

## Run locally

```bash
pip install -e ".[dev]"
pytest -v
python -m calculator add 2 3
```
