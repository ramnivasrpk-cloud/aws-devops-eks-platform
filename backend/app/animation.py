
import requests
from app.config import REPLICATE_API_TOKEN, REPLICATE_MODEL_VERSION

def create_animation(image_url, prompt):
    if not REPLICATE_API_TOKEN or not REPLICATE_MODEL_VERSION:
        raise RuntimeError("AI provider configuration is missing")

    response = requests.post(
        "https://api.replicate.com/v1/predictions",
        headers={
            "Authorization": f"Bearer {REPLICATE_API_TOKEN}",
            "Content-Type": "application/json"
        },
        json={
            "version": REPLICATE_MODEL_VERSION,
            "input": {
                "image": image_url,
                "prompt": prompt
            }
        },
        timeout=30
    )

    response.raise_for_status()
    return response.json()

