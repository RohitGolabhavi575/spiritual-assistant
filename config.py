# config.py
from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

QDRANT_HOST = "localhost"
QDRANT_PORT = 7000

COLLECTION_NAME = "spiritual_knowledge"

EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

TOP_K = 5
MIN_SCORE = 0.4
