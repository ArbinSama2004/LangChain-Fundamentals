"""
Case scenario, a user is about to ask about his/her refund. For that we need the previos chat history to be sent to our model and for that we use message placeholder
"""

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
# chat template
chat_template = ChatPromptTemplate([
    ('system','You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])

chat_history = []
# load chat history
with open('02-prompts/chat_history.txt') as f:
    # extend is used to unpack the list of lines returned by f.readlines() to add each line individually to the list
    chat_history.extend(f.readlines())

print(chat_history)

# create prompt
prompt = chat_template.invoke({'chat_history':chat_history, 'query':'Where is my refund'})

print(prompt)