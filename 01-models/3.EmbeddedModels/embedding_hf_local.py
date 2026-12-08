from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

user_query = input('Embed any sentence using sentence transformer:\t')
query_embedding = embeddings.embed_query(user_query)

print(query_embedding)
print("Embedding dimensions:", len(query_embedding))