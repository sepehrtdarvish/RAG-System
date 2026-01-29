import yaml
from sentence_transformers import SentenceTransformer

def embed_text(text):
    with open("configs.yaml", "r") as f:
        config = yaml.safe_load(f)
    
    model_name = config["model"]["name"]
    model = SentenceTransformer(model_name)
    
    embedding = model.encode(text)
    
    return embedding