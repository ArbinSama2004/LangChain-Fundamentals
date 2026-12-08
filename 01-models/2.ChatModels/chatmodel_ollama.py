"""
here are some pre-requisites to run this script
1. make sure ollama is installed locally
2. make sure to pull qwen2.5:1.5b model, using this command: ollama pull qwen2.5:1.5b
"""

from langchain_ollama import ChatOllama

model = ChatOllama(
    model = 'qwen2.5:1.5b',
    temperature = 1.5,
    num_predict=100
)

user_input = input("Ask question to ollama locally installed qwen2.5:1.5b model:\t")
response = model.invoke(user_input)
print(response.content)
