import chromadb
import os
import json
import ollama

# ======= CHROMADB CONFIGURATION =======
CHROMA_HOST = os.getenv("CHROMADB_HOST")
CHROMA_PORT = os.getenv("CHROMADB_PORT")
if not CHROMA_HOST or not CHROMA_PORT:
    raise RuntimeError("'CHROMA_DB' and 'CHROMA_PORT' must be setted")
chroma_client = chromadb.HttpClient(host=CHROMA_HOST, port=CHROMA_PORT)
collection = chroma_client.get_or_create_collection(
    name="articles",
    configuration={
        "space": "cosine", # the only one changed, the rest keep defaults
        "ef_construction": 100,
        "ef_search": 100,
        "max_neighbors": 16,
        "resize_factor": 1.2,
        "batch_size":	100,
        "sync_threshold":	1000,
    }
)

# ======= OLLAMA CONFIGURATION =======
EMBEDDINGS_MODEL_NAME = "nomic-embed-text-v2-moe:latest"
OLLAMA_HOST = os.getenv("OLLAMA_HOST")
ollama_client = ollama.Client(host=OLLAMA_HOST)
ollama_client.pull(model=EMBEDDINGS_MODEL_NAME)

SOURCE_FILE_PATH = "./data/articles.json"

def main():
    
    with open(SOURCE_FILE_PATH, "r") as f:
        articles = json.load(f)

    total = len(articles)
    print(f"Found {len(articles)} in source.")

    ignored = 0

    for article in articles:
        article_id = article["id"]
        ids = collection.get(ids=[article_id])["ids"]
        if ids:
            print(f"The article with id {article_id} already exists. Ignoring.")
            ignored += 1
            continue

        title = article["title"]
        summary = article["summary"]
        to_embed = f"search_document: {title}. {summary}. Tags: {', '.join(article['tags'])}"
        vector = ollama_client.embed(EMBEDDINGS_MODEL_NAME, to_embed).embeddings[0]

        collection.add(
            ids=[article_id],
            embeddings=[vector],
            documents=[to_embed + ".\n" + article["content"]],
            metadatas=[{"title": title, "date": article["date"], "url": article["url"]}]
        )

    print(f"{total-ignored} documents added ({ignored} ignored)")

if __name__ == "__main__":
    main()