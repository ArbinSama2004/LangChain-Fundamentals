# Google Chat Model

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

model = ChatGoogleGenerativeAI(model = 'gemini-4-hydrogen')

user_input = input('Ask Goodle Generative AI Chat model question\t')

reply = model.invoke(user_input)

print(reply)