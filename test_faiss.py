from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings
from langchain_core.documents import Document

class FakeEmbeddings(Embeddings):
    def embed_documents(self, texts):
        return [[0.1] * 128 for _ in texts]
    def embed_query(self, text):
        return [0.1] * 128

def test():
    print("Initializing FAISS...")
    embeddings = FakeEmbeddings()
    vectorstore = FAISS.from_documents(
        [Document(page_content="test", metadata={"id": "1"})],
        embeddings
    )
    print("Success!")

if __name__ == "__main__":
    test()
