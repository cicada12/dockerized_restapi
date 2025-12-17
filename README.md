## Run Locally
pip install -r requirements.txt
uvicorn main:app --reload

## Run with Docker
docker build -t backend-service .
docker run -p 8000:8000 backend-service

## Endpoints
- GET /health
- POST /process
