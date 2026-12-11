# CI/CD Pipeline & Automated Testing

## 1. Pytest Suite (`tests/test_api.py`)
- **Mock Data:** Tests use synthetic fixtures, meaning they do not require downloading the 100MB Olist dataset during CI.
- **Coverage:** 
  - Health check (`/health`).
  - Valid payload prediction (Late Delivery, Sentiment).
  - Invalid payload validation (e.g., negative lead days returns HTTP 422).
  - Schema validation.

## 2. GitHub Actions Workflow (`.github/workflows/ci-cd.yml`)
- **Trigger:** Push to `main` or Pull Request to `main`.
- **Steps:**
  1. Checkout code.
  2. Set up Python 3.11.
  3. Install dependencies from `requirements.txt`.
  4. Run `pytest`. (Fails the pipeline if any test fails).
  5. Build the Docker image.
  6. Login to Docker Hub using `DOCKER_USERNAME` and `DOCKER_PASSWORD` (stored in GitHub Secrets).
  7. Push the image (`latest` and commit SHA tags).

## 3. Evidence
- **GitHub Actions Run:** (Screenshot attached of the green checkmark).
- **Docker Hub Link:** [https://hub.docker.com/r/simhasworld/smart-retail-api](https://hub.docker.com/r/simhasworld/smart-retail-api)