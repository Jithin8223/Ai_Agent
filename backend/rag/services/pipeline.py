from rag.services.loader import DocumentLoader
from rag.services.splitter import DocumentSplitter
from rag.services.vectorstore import VectorStoreService

from llm.services.chat import ChatService


class RAGPipeline:

    def __init__(self):
        self.loader = DocumentLoader()
        self.splitter = DocumentSplitter()
        self.vectorstore = VectorStoreService()
        self.llm = ChatService()

    def process(self, file_path):
        documents = self.loader.load(file_path)
        chunks = self.splitter.split(documents)
        self.vectorstore.add_documents(chunks)
        return len(chunks)

    def query(self, question):
        docs = self.vectorstore.get_db().similarity_search(
            question,
            k=4,
        )

        context = "\n\n".join(doc.page_content for doc in docs)

        prompt = f"""
You are an AI assistant.

Answer ONLY using the context below.

If the answer is not found in the context, reply:

I don't know based on the uploaded documents.

Context:
{context}

Question:
{question}

Answer:
"""

        answer = self.llm.ask(prompt)

        return {
            "answer": answer,
            "sources": len(docs),
        }