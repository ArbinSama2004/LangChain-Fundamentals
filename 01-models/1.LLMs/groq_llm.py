from langchain_groq import ChatGroq
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

response = llm.invoke("Explain LangChain in one sentence.")
print(response.content)
