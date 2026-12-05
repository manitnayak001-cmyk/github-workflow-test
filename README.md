
# AI Engineer Starter

Reusable starter template for AI engineering projects.

## Tech Stack

- Python 3.11
- FastAPI
- uv
- Ruff
- Pytest
- Docker
- GitHub Actions

## Local Setup

```bash
git clone YOUR_REPOSITORY_URL
cd ai-engineer-starter

uv lock
./scripts/bootstrap.sh
```

## Run Application

```bash
uv run uvicorn main:app --reload
```

## Run Tests

```bash
uv run pytest
```

## Code Quality

```bash
uv run ruff check .
uv run ruff format .
```

## Docker

```bash
docker build -t ai-engineer-starter:v1 .
docker run -p 8000:8000 ai-engineer-starter:v1
```

## API Documentation

http://localhost:8000/docs
