from chromadb import PersistentClient
from django.conf import settings
import os


class ChromaService:

    def __init__(self):

        db_path = os.path.join(
            settings.BASE_DIR,
            "database",
            "chroma"
        )

        self.client = PersistentClient(path=db_path)

        self.collection = self.client.get_or_create_collection(
            name="documents"
        )

    def add_documents(
        self,
        document_id,
        chunks,
        embeddings,
        metadata=None,
    ):
        """
        Store chunks in ChromaDB.
        """

        ids = []
        metadatas = []

        for index, chunk in enumerate(chunks):

            ids.append(
                f"{document_id}_{index}"
            )

            meta = {
                "document_id": str(document_id),
                "chunk_index": index,
            }

            if metadata:
                meta.update(metadata)

            metadatas.append(meta)

        self.collection.add(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas,
        )

    def similarity_search(
        self,
        embedding,
        top_k=5,
    ):
        """
        Search similar chunks.
        """

        results = self.collection.query(
            query_embeddings=[embedding],
            n_results=top_k,
        )

        return results

    def delete_document(
        self,
        document_id,
    ):
        """
        Delete all vectors of a document.
        """

        self.collection.delete(
            where={
                "document_id": str(document_id)
            }
        )

    def get_all_documents(self):

        return self.collection.get()