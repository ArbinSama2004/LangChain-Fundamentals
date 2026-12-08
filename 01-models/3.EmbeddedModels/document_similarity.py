"""
here are some pre-requisites to run this script
1. make sure ollama is installed locally
2. make sure to pull nomic-embed-text embedding model, using this command: ollama pull nomic-embed-text
"""

from langchain_ollama import OllamaEmbeddings
from sklearn.metrics.pairwise import cosine_similarity

embedding = OllamaEmbeddings(
    model = 'nomic-embed-text',
    dimensions = 256
)

documents = [
    "Artificial Intelligence (AI), machine that can perform human tasks",
    "Machine Learning (ML), learns from data",
    "Deep Learning (DL), learns complex pattern",
    "RAG also known as Retrieval Augmented Generation, can answer from out private data",
    "Agentic AI, agent that can act autonomously"
]

query = input('Know about AI, ML, DL, RAG, Agentic AI\t')

document_embedding = embedding.embed_documents(documents)
query_embedding = embedding.embed_query(query)

# cosine_similarity takes 2d list only, and since query embedding is 1D list/ vector, we pass query embedding into list []

print('Cosine similarity of query with each document',cosine_similarity([query_embedding],document_embedding))
scores = cosine_similarity([query_embedding],document_embedding)[0]

# enumerate function to add index in our scores and sorting the scores, higher similar score is in the last index, our own retrieval function
index, score = sorted(list(enumerate(scores)), key= lambda scores:scores[1])

print('User:',query)
print('Bot:',documents[index])
print("Similarity score is: ", score)