"""
Implemeted system, human, ai messages in langchain
"""

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_ollama import ChatOllama

model = ChatOllama(
    model= 'qwen2.5:1.5b',
    num_predict=256,
    temperature=1
)

messages = [
    SystemMessage(content='You are a helpful assistant'),
    HumanMessage(content='Tell me about LLM')
]

response = model.invoke(messages)

messages.append(AIMessage(content=response.content))

print(messages)
