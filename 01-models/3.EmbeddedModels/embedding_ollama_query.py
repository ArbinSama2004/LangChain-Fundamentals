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

user_query = input("prompt to embed using Ollama's locally installed nomic-embed-text model:\t")
result = embedding.embed_query(user_query)

print(result)

print("Data type:", type(result))
print("Number of dimensions:", len(result))
print("Element type:", type(result[0]))