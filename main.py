from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "success", "message": "Aniket's FastAPI is running live!"}

# Prometheus metrics expose karne ke liye
Instrumentator().instrument(app).expose(app)