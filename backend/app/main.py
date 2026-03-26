from fastapi import FastAPI
from app.routes.reconstruction import router as reconstruction_router

app = FastAPI(title="Fingerprint Restoration API", version="1.0.0")

app.include_router(reconstruction_router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "Welcome to Fingerprint Restoration API"}