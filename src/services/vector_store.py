from langchain_chroma import Chroma

from .embeddings import embeddings_model

import os

CHROMA_HOST = os.getenv("CHROMADB_HOST")
CHROMA_PORT = os.getenv("CHROMADB_PORT")
if not CHROMA_HOST or not CHROMA_PORT:
    raise RuntimeError("'CHROMA_DB' and 'CHROMA_PORT' must be setted")
CHROMA_COLLECTION_NAME  = "articles"

vector_db = Chroma(
    host=CHROMA_HOST,
    port=CHROMA_PORT,
    embedding_function=embeddings_model,
    collection_name=CHROMA_COLLECTION_NAME
)