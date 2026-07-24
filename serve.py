from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

class RatingRequest(BaseModel):
    issuer: str
    rating: str
    trend: str

@app.post("/generate-rationale")
def generate_rationale(req: RatingRequest):
    prompt = f"Morningstar DBRS assigns a credit rating of {req.rating} with a {req.trend} trend to {req.issuer}."
    
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3",
            "prompt": prompt,
            "stream": False
        }
    )
    
    result = response.json()
    return {
        "issuer": req.issuer,
        "rating": req.rating,
        "trend": req.trend,
        "rationale": result["response"]
    }

@app.get("/health")
def health():
    return {"status": "ok"}
