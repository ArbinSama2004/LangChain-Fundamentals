from langchain_groq import ChatGroq
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

llm = ChatGroq(
    model="openai/gpt-oss-120b", 
    temperature=0
)

user_input = input("Ask any question to LLM:\t")
response = llm.invoke(user_input)

print(response.content)
