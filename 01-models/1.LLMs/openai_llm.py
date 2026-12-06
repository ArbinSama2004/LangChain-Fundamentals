# import OpenAI, is a base LLM model, you can find it by clicking OpenAI while holding ctrl or cmd

from langchain_openai import OpenAI
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

llm = OpenAI(model='gpt-3.5-turbo-instruct')

result = llm.invoke("What is the capital of Nepal")

print(result)
