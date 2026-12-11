# CI/CD Demo

Small FastAPI app with user search and a report endpoint, built to
practice a CI pipeline with GitHub Actions.

## Run locally
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload
    # open http://127.0.0.1:8000/docs

## Test and lint
    ruff check .
    pytest -v

## Pipeline
`.github/workflows/ci.yml` lints and tests on every PR and push to main.
Branch protection on main requires the check to pass before merging.
