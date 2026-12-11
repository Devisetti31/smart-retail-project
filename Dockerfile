# 1. Use a supported Python base image (Slim version to keep image size small)
FROM python:3.11-slim

# 2. Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=3121

# Set the working directory inside the container
WORKDIR /app

# 3. Install system dependencies (needed for some ML libraries)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 4. Install Python dependencies
# Copy requirements first to leverage Docker layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy application code and required model artifacts
COPY app/ ./app/
COPY artifacts/ ./artifacts/

# 6. Expose the port the app runs on
EXPOSE 3121

# 7. Define the production start command
# We use 0.0.0.0 so it is accessible outside the container
CMD ["uvicorn", "app.api.main:app", "--host", "0.0.0.0", "--port", "3121"]