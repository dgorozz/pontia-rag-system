from langchain_ollama import OllamaEmbeddings
import os

EMBEDDINGS_MODEL_NAME = "nomic-embed-text-v2-moe:latest"

embeddings_model = OllamaEmbeddings(
    model=EMBEDDINGS_MODEL_NAME,
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
)