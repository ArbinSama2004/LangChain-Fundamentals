# Apart from OpenAI Base Model, Groq model is Chat model, takes string/text/prompt as input, output being a AI message
# reply/output contains (content -> here is the ChatModel response, prompt_time, prompt_tokens, metadata, tool_calls, model_name, etc)

from langchain_groq import ChatGroq
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

model = ChatGroq(model="openai/gpt-oss-120b")

user_input = input("Ask any question to Groq Chat Model\t")
result = model.invoke(user_input)

print(result)
print()
print('Retrieve only the content/reply:\t',result.content) # to access just the content