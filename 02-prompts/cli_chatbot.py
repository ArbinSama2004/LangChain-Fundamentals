"""
cli chatbot
"""
# to label the system, ai, human message so that when the chat_history gets longer, ai model can understand human message, ai message and system message
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_ollama import ChatOllama

model = ChatOllama(
    model = 'qwen2.5:1.5b', 
    num_predict = 256,
    temperature = 1 
)

# simple memory created using list with system message
chat_history = [
    SystemMessage(content='You are a helpful AI assitant')
]
print('!! To exit the loop enter bye or quit !!')
print()

while True:
    user_input = input('You: ')
    if user_input == 'bye' or user_input == 'quit':
        break
    else:
        chat_history.append(HumanMessage(content=user_input))
        # invoke is flexible enough for a single input or a list of input
        response = model.invoke(chat_history)
        chat_history.append(AIMessage(content=response.content))
        print('AI:',response.content)
        print()

print()
# show entire chat history
print('!!!! Your conversation !!!!\n', chat_history)