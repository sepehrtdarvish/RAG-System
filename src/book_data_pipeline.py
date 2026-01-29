import chunk
import os
import uuid
import pypdf
import chromadb
from utils import embed_text
import yaml

class BookEmbbedPipeline:
    DATA_PATH = 'data/'

    def __init__(self, db_path="./chroma_db"):
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_or_create_collection(name="my_collection")
        self.file_name = self.get_file_name()
        


    def get_file_name(self):
        with open("configs.yaml", "r") as f:
            config = yaml.safe_load(f)
            return config['book_data']['name']


    def load_pdfs_from_data(self):
        """
        loads the book and returns the text content
        """
        filepath = os.path.join(self.DATA_PATH, self.fileـname)
        text = ""

        with open(filepath, "rb") as f:
            reader = pypdf.PdfReader(f)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        
        return text


    def chunk_and_embed(self, chunk_size=500):
        """
        chuncks and embbeds the book using the embbeder function in utils.
        """
        processed_data = []

        text = self.load_pdfs_from_data()
            
        chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
            
        for chunk in chunks:
            embedding = embed_text(chunk)
                
            processed_data.append({
                "id": str(uuid.uuid4()),
                "text": chunk,
                "embedding": embedding,
                "metadata": {"source": self.file_name}
            })

        return processed_data


    def save_to_vectordb(self, processed_data):
        """
        saves proccessed data to Vector DB
        """
        if not processed_data:
            return

        ids = [item["id"] for item in processed_data]
        embeddings = [item["embedding"] for item in processed_data]
        documents = [item["text"] for item in processed_data]
        metadatas = [item["metadata"] for item in processed_data]

        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )
        print(f"{len(ids)} chunk saved to VectorDB.")


    def run(self):
        chunks_and_embbeds = self.chunk_and_embed()
        self.save_to_vectordb(processed_data=chunks_and_embbeds)