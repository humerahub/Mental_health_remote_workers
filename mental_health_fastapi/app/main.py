from fastapi import FastAPI
from app.scheduler import start_scheduler
from app.api import predict

app = FastAPI(title="Mental Health ML System")

@app.on_event("startup")
def startup():
    start_scheduler()

@app.get("/")
def health():
    return {"status": "running"}

app.include_router(predict.router, prefix="/ml")