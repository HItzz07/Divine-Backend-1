import os
import json
import sys
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

# Configuration
FAISS_INDEX_PATH = "faiss_index"
OLLAMA_MODEL = "llama3.2:3b"

def ingest_data():
    try:
        print(f"Initializing OllamaEmbeddings with model: {OLLAMA_MODEL}")
        embeddings = OllamaEmbeddings(model=OLLAMA_MODEL)

        json_path = os.path.join("data", "gita_sample.json")
        print(f"Loading data from {json_path}")
        with open(json_path, "r") as f:
            data = json.load(f)

        documents = []
        for item in data:
            doc = Document(
                page_content=item["text"],
                metadata={
                    "id": item["id"],
                    "chapter": item["metadata"]["chapter"],
                    "verse": item["metadata"]["verse"],
                    "topics": ",".join(item["metadata"]["topics"]),
                    "meaning": item["metadata"]["meaning"]
                }
            )
            documents.append(doc)

        print(f"Adding {len(documents)} documents to FAISS...")
        
        # Create FAISS index from documents
        vectorstore = FAISS.from_documents(
            documents=documents,
            embedding=embeddings
        )
        
        # Save the index locally
        print(f"Saving FAISS index to {FAISS_INDEX_PATH}...")
        vectorstore.save_local(FAISS_INDEX_PATH)
        
        print("Ingestion process completed successfully!")

    except Exception as e:
        print(f"CRITICAL ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    ingest_data()
