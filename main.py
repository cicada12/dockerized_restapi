from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InputData(BaseModel):
    text: str

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/process")
def process_data(data: InputData):
    return {
        "original_text": data.text,
        "length": len(data.text)
    }
