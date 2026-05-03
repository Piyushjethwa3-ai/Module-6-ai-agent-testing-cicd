#!/bin/bash
set -e

mkdir -p reports

echo "Running unit tests..."
pytest tests/unit --junitxml=reports/unit-results.xml

echo "Running contract tests..."
pytest tests/contract --junitxml=reports/contract-results.xml

echo "Running agent behavior tests..."
pytest tests/agent --junitxml=reports/agent-results.xml

echo "Running mocked E2E tests..."
pytest tests/e2e --junitxml=reports/e2e-results.xml

echo "Running safety tests..."
pytest tests/safety --junitxml=reports/safety-results.xml
