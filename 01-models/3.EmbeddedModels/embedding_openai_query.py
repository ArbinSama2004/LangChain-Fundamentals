from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(
    model = 'text-embedding-3-large', 
    # each embedding vector produced by this code will be a Python list containing exactly 32 float values.
    dimensions = 32
)

# we can pass string/ user_query in the embed_query() to convert it into vector
user_query = input('prompt to embed using openai text-embedding-3-large model:\t')
result = embedding.embed_query('Capital of Nepal is Kathmandu')
print(result)

# output: 32 float values in python list