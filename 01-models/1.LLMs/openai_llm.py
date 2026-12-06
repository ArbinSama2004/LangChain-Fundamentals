# import OpenAI, is a base llm model, takes string and output string

from langchain_openai import OpenAI
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

llm = OpenAI(model='gpt-3.5-turbo-instruct')

user_input = input("Ask question to LLM\t")
result = llm.invoke(user_input)

print(result)
