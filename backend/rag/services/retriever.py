from .vectorstore import VectorStoreService


class RetrieverService:

    def __init__(self):
        self.vectorstore = VectorStoreService()

    def retrieve(
        self,
        question,
        k=4,
    ):
        return self.vectorstore.get_db().similarity_search(
            question,
            k=k,
        )