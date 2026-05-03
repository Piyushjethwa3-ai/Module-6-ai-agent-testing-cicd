# AI Agent Testing CI/CD Teaching Package

This repository shows how to convert AI agent tests into CI/CD-ready automated tests.

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run all tests

```bash
pytest tests
```

## Run by category

```bash
pytest tests/unit
pytest tests/contract
pytest tests/agent
pytest tests/e2e
pytest tests/safety
```

## Run teaching script

```bash
bash scripts/run_local_tests.sh
python scripts/generate_report.py
```

## CI/CD workflows

- `.github/workflows/ci.yml`: pull request and main branch CI
- `.github/workflows/staging-e2e.yml`: staging smoke E2E validation
- `.github/workflows/nightly-regression.yml`: scheduled regression testing

## Teaching point

Mocked tests run in pull requests. Real API tests should be restricted to staging or scheduled workflows using secrets.
