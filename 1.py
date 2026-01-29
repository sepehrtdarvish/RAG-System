import requests
import os


API_URL = "https://api-inference.huggingface.co/models/MCINext/Hakim"
headers = {"Authorization": f"Bearer {os.getenv('HF_TOKEN')}"}

def embed_text(text):
    payload = {
        "inputs": text,
        "options": {"wait_for_model": True}
    }
    
    response = requests.post(API_URL, headers=headers, json=payload)
    
    if response.status_code != 200:
        print(f"Error: {response.text}")
        return []
        
    return response.json()