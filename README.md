# QA Portfolio API

FastAPI backend used as a stable, portfolio-friendly target for API automation.

## Why this exists

GitHub Pages is static-only, so it cannot host a real backend runtime. This API is designed to be deployed separately and consumed by:
- API test suites (pytest, Postman, k6)
- optional frontend calls from your static portfolio site

## Local run

From this folder:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Health check:

```bash
curl http://localhost:8000/health
```

## Deploy on Render (recommended)

This repo already includes:
- Docker build config in Dockerfile
- initial Render service definition in render.yaml

### 1. Create the Render service

1. Sign in to Render.
2. Choose New +, then Web Service.
3. Connect your GitHub account and select your repository.
4. If this API is in a subfolder, set Root Directory to qa-portfolio-api.
5. Set Environment to Docker.
6. Set Name to qa-portfolio-api (or any unique name).
7. Set Plan to Free (or paid if you want no cold starts).
8. Set Health Check Path to /health.
9. Create Web Service.

Render will build and deploy automatically.

### 2. Configure environment variables in Render

In Render service settings, add:

- CORS_ALLOW_ORIGINS
  - Leave empty if this API is only used by test clients.
  - Set it if browser code from GitHub Pages will call the API.
  - Example value:
    - https://YOUR_GITHUB_USERNAME.github.io
    - or specific project page URL such as https://YOUR_GITHUB_USERNAME.github.io/qa-portfolio-livesite

No secrets are required for this demo API by default.

### 3. Verify deployment

After deploy, open:

- https://YOUR-RENDER-SERVICE.onrender.com/health

Expected response:

```json
{"status":"ok"}
```

## Use this API in qa-automation-template

Run API tests against your Render URL by setting environment variables:

```bash
export API_BASE_URL="https://YOUR-RENDER-SERVICE.onrender.com"
export API_TARGET_PROFILE="jsonplaceholder"
pytest -m "api and smoke"
```

Or full API coverage:

```bash
pytest -m "api"
```

## Suggested GitHub Actions setup

In your test repository workflow, replace API target:

- API_BASE_URL: https://YOUR-RENDER-SERVICE.onrender.com
- API_TARGET_PROFILE: jsonplaceholder

This keeps your suite behavior stable while moving off public demo endpoints.

## Notes for portfolio credibility

- Prefer running against your own hosted API over public shared APIs.
- Keep API_BASE_URL environment-driven so local and CI can target different environments.
- If your frontend fetches this API from browser JS, CORS_ALLOW_ORIGINS must include the GitHub Pages origin.
