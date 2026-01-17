import chromadb

def check():
    client = chromadb.PersistentClient(path="./chroma_db")
    collection = client.get_collection(name="divine-wisdom")
    print(f"Collection count: {collection.count()}")
    results = collection.get()
    print(f"IDs: {results['ids']}")

if __name__ == "__main__":
    check()
