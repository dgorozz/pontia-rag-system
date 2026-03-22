#!/bin/bash

/bin/ollama serve &
pid=$!

sleep 5

echo "🔴 Retrieve llm model..."
ollama pull mistral:7b

echo "🔴 Retrieve embeddings model..."
ollama pull nomic-embed-text-v2-moe:latest

touch /tmp/models_ready
echo "🟢 Done and signal file created!"

wait $pid