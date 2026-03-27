FROM python:3.9-slim

WORKDIR /app

COPY main.py /app/

RUN pip install fastapi uvicorn prometheus-fastapi-instrumentator

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]