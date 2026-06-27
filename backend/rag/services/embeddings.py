import ollama
from django.conf import settings


class EmbeddingService:
    """
    Generate embeddings using Ollama's nomic-embed-text model.
    """

    def __init__(self):
        self.model = getattr(
            settings,
            "OLLAMA_EMBED_MODEL",
            "nomic-embed-text"
        )

    def generate_embedding(self, text: str):
        """
        Generate embedding for a single text.
        """

        response = ollama.embeddings(
            model=self.model,
            prompt=text
        )

        return response["embedding"]

    def generate_embeddings(self, texts):
        """
        Generate embeddings for multiple chunks.
        """

        embeddings = []

        for text in texts:
            embedding = self.generate_embedding(text)
            embeddings.append(embedding)

        return embeddings