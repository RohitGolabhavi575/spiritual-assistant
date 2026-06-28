# rag/retrieval.py

from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

from config import (
    EMBEDDING_MODEL,
    QDRANT_HOST,
    QDRANT_PORT,
    COLLECTION_NAME,
    TOP_K,
    MIN_SCORE
)

model = SentenceTransformer(
    EMBEDDING_MODEL
)

qdrant_client = QdrantClient(
    host=QDRANT_HOST,
    port=QDRANT_PORT
)


def retrieve(question):
    GREETINGS = [
    "hi",
    "hello",
    "hey",
    "heyy",
    "namaste",
    "good morning",
    "good evening"
     ]

    if question.lower().strip() in GREETINGS:
        return """
            🙏 Hello! I'm your Spiritual Assistant.

            Ask me anything about:

            • Bhagavad Gita
            • Premanand Maharaj's teachings
            • Dharma
            • Karma
            • Devotion
            • Spiritual practice
        """

    query_vector = model.encode(question)

    results = qdrant_client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector.tolist(),
        limit=TOP_K
    )

    filtered = [
        point
        for point in results.points
        if point.score >= MIN_SCORE
    ]

    return filtered