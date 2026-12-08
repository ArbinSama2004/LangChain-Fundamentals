"""
here are some pre-requisites to run this script
1. make sure ollama is installed locally
2. make sure to pull nomic-embed-text embedding model, using this command: ollama pull nomic-embed-text
"""

from langchain_ollama import OllamaEmbeddings

embedding = OllamaEmbeddings(
    model = 'nomic-embed-text',
    dimensions = 32
)

docs = [
    "The capital of Nepal is Kathmandu",
    "The capital of Germany is Berlin",
    "The capital of Finland is Helsinki"
]

result = embedding.embed_documents(docs)
print(result)
