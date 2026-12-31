from fastapi import FastAPI

app = FastAPI(
    title="ForensiX API",
    description="Digital Forensics Investigation & Evidence Management Platform",
    version="1.0.0"
)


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