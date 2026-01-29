from fastapi import FastAPI
from pydantic import BaseModel
from utils import get_most_similar_text

app = FastAPI()

class InputData(BaseModel):
    text: str

@app.post("/process")
def process_text(data: InputData):
    input_text = data.text
    
    similar_text = get_most_similar_text()

    
    
    return {"result": similar_text}