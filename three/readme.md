locust -f app/locust.py --host=http://localhost:8000
uvicorn app/main:app --reload