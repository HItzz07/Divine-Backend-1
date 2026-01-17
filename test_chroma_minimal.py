import chromadb

def minimal():
    print("Connecting...")
    client = chromadb.PersistentClient(path="./test_chroma")
    print("Getting or creating collection...")
    collection = client.get_or_create_collection(name="test")
    print("Adding document...")
    collection.add(
        ids=["1"],
        documents=["hello world"]
    )
    print("Success!")

if __name__ == "__main__":
    minimal()
