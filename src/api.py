from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InputData(BaseModel):
    text: str

@app.post("/process")
def process_text(data: InputData):
    input_text = data.text
    
    # ==============================================
    # محل انجام کارها (Logic)
    # ==============================================
    
    # ...
    
    output_text = "این یک متن خروجی نمونه است"
    
    # ==============================================
    
    return {"result": output_text}