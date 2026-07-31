# System Monitor API

A lightweight Flask-based REST API designed to expose core system metrics (CPU, RAM, Disk, Hostname). Fully containerized and integrated with CI/CD automation.

## Features

- **REST API Endpoints:** 
  - `GET /health` — Simple health check service status.
  - `GET /system` — Fetches real-time host metrics (CPU %, Memory %, Disk %, Hostname).
- **Containerization:** Ready-to-go `Dockerfile` and `docker-compose.yml` configurations.
- **CI/CD Pipeline:** Automated linting/testing and Docker image building triggers on every push.

## Technologies

- Python 3 / Flask
- `psutil` (System monitoring library)
- Docker & Docker Compose
- CI/CD (GitHub Actions / GitLab CI architecture concepts)

## API Examples

**Response from `/system`:**
```json
{
  "hostname": "server01",
  "cpu": 35.2,
  "memory": 62.1,
  "disk": 44.0
}
```

## How to Run

### Using Docker Compose
```bash
docker-compose up --build
```
The API will be available locally at `http://localhost:5000`.

## Purpose
Educational project showcasing backend API development, environment containerization, and DevOps CI/CD automation practices.
