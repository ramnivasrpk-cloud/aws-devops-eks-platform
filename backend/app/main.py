
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.storage import create_upload_url
from app.animation import create_animation

app = FastAPI(title="PhotoMotion AI API")

class UploadRequest(BaseModel):
    filename: str
    content_type: str

class AnimateRequest(BaseModel):
    image_url: str
    prompt: str

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/upload-url")
def upload_url(data: UploadRequest):
    if data.content_type not in ["image/jpeg", "image/png", "image/webp"]:
        raise HTTPException(400, "Unsupported image format")

    try:
        return create_upload_url(data.filename, data.content_type)
    except Exception:
        raise HTTPException(500, "Could not create upload URL")

@app.post("/animate")
def animate(data: AnimateRequest):
    try:
        return create_animation(data.image_url, data.prompt)
    except Exception:
        raise HTTPException(502, "AI animation request failed")

