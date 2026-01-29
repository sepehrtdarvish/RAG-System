import os
import uuid
import pypdf
import chromadb
import yaml
from utils import embed_text

class BookEmbbedPipeline:
    DATA_PATH = 'data/'

    def __init__(self):
        # اتصال به سرویس داکر ChromaDB
        db_host = os.getenv("CHROMA_HOST", "chromadb")
        db_port = os.getenv("CHROMA_PORT", "8000")
        
        self.client = chromadb.HttpClient(host=db_host, port=int(db_port))
        
        # اصلاح پرانتز ()
        col_name = self.get_collection_name()
        self.collection = self.client.get_or_create_collection(name=col_name)
        
        self.file_name = self.get_file_name()

    def get_collection_name(self):
        with open("configs.yaml", "r") as f:
            config = yaml.safe_load(f)
            return config['db']['collection_name']

    def get_file_name(self):
        with open("configs.yaml", "r") as f:
            config = yaml.safe_load(f)
            return config['book_data']['name']

    def load_pdfs_from_data(self):
        # اصلاح تایپو file_name
        filepath = os.path.join(self.DATA_PATH, self.file_name)
        text = ""
        # هندل کردن ارور اگر فایل نبود
        if not os.path.exists(filepath):
            print(f"Error: File {filepath} not found.")
            return ""

        with open(filepath, "rb") as f:
            reader = pypdf.PdfReader(f)
            for page in reader.pages:
                text_page = page.extract_text()
                if text_page:
                    text += text_page + "\n"
        return text

    def chunk_and_embed(self, chunk_size=500):
        processed_data = []
        text = self.load_pdfs_from_data()
        
        if not text:
            return []

        # چانک کردن
        chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
        
        print(f"Processing {len(chunks)} chunks...")
        
        for chunk in chunks:
            # استفاده از مدل لود شده در حافظه
            embedding = embed_text(chunk)
                
            processed_data.append({
                "id": str(uuid.uuid4()),
                "text": chunk,
                "embedding": embedding,
                "metadata": {"source": self.file_name}
            })

        return processed_data

    def save_to_vectordb(self, processed_data):
        if not processed_data:
            print("No data to save.")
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
        print(f"Success: {len(ids)} chunks saved to VectorDB (Remote).")

    def run(self):
        print("Starting Pipeline...")
        chunks_and_embbeds = self.chunk_and_embed()
        self.save_to_vectordb(processed_data=chunks_and_embbeds)