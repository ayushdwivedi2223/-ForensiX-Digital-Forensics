from fastapi import FastAPI
from app.routes.auth import router as auth_router
from app.routes.admin import router as admin_router

app = FastAPI(
    title="ForensiX API",
    description="Digital Forensics Investigation & Evidence Management Platform",
    version="1.0.0"
)
app.include_router(admin_router)
app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to ForensiX",
        "project": "Digital Forensics Investigation Platform",
        "status": "Running Successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ForensiX Backend"
    }