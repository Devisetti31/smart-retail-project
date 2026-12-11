# Docker Containerization

## 1. Dockerfile Configuration
- **Base Image:** `python:3.11-slim`
- **Dependencies:** Installed via `requirements.txt`.
- **Security:** No secrets baked into the image.
- **Port:** Exposed on `3121`.

## 2. Build and Push
```bash
docker build -t smart-retail-api:v1 .
docker tag smart-retail-api:v1 simhasworld/smart-retail-api:v1
docker push simhasworld/smart-retail-api:v1