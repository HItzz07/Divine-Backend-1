from langchain_core.embeddings import Embeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os

class FakeEmbeddings(Embeddings):
    def embed_documents(self, texts):
        return [[0.1] * 128 for _ in texts]
    def embed_query(self, text):
        return [0.1] * 128

def test():
    print("Initializing Chroma...")
    embeddings = FakeEmbeddings()
    vectorstore = Chroma(
        collection_name="test_collection",
        embedding_function=embeddings,
        persist_directory=None
    )
    print("Adding document...")
    doc = Document(page_content="test", metadata={"id": "1"})
    vectorstore.add_documents([doc])
    print("Success!")

if __name__ == "__main__":
    test()
