# Day 44 — Packaged AI Product (`ai-suite-product`)

A clean, installable Python package following modern `pyproject.toml` standards.

## Run Demo Immediately
```bash
python run_product.py
```

## Install Locally as a Package
```bash
pip install -e .
ai-suite-demo
```

## Run Unit Tests
```bash
python tests/test_package.py
```

## Build Docker Image
```bash
docker build -t ai-suite-product .
docker run --rm ai-suite-product
```
