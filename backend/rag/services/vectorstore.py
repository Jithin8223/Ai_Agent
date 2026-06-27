from django.conf import settings

from langchain_community.vectorstores import Chroma

from .embeddings import EmbeddingService


class VectorStoreService:

    def __init__(self):

        self.db = Chroma(
            persist_directory=settings.CHROMA_DB_PATH,
            embedding_function=EmbeddingService().get_embedding(),
        )

    def add_documents(self, documents):

        self.db.add_documents(documents)

        self.db.persist()

    def get_db(self):
        return self.db