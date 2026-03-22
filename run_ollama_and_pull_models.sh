#!/bin/bash

# Start Ollama in the background.
/bin/ollama serve &
# Record Process ID.
pid=$!

# Pause for Ollama to start.
sleep 5

echo "🔴 Retrieve llm model..."
ollama pull mistral:7b

echo "🔴 Retrieve embeddings model..."
ollama pull nomic-embed-text-v2-moe:latest

echo "🟢 Done!"

# Wait for Ollama process to finish.
wait $pid