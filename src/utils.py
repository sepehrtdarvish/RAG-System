import yaml
from sentence_transformers import SentenceTransformer
import torch

def get_device():
    if torch.cuda.is_available():
        return "cuda"
    elif torch.backends.mps.is_available():
        return "mps"
    return "cpu"

try:
    with open("configs.yaml", "r") as f:
        config = yaml.safe_load(f)
        model_name = config["model"]["name"]
except Exception as e:
    model_name = "sentence-transformers/all-MiniLM-L6-v2"

DEVICE = get_device()
print(f"Loading Model '{model_name}' on: {DEVICE}...")
model = SentenceTransformer(model_name, device=DEVICE)

def embed_text(text):
    embedding = model.encode(text)
    
    return embedding.tolist()