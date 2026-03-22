from langchain_ollama import ChatOllama
import os

LLM_MODEL_NAME = "mistral:7b"

llm = ChatOllama(
    model=LLM_MODEL_NAME,
    num_predict=250,
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
)