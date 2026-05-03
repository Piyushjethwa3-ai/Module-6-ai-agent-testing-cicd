#!/bin/bash
set -e

mkdir -p reports
pytest tests/e2e tests/safety --junitxml=reports/e2e-safety-results.xml
