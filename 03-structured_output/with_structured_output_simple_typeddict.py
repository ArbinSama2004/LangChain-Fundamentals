"""
Simple typed dict use case to review a sentiment
"""

from langchain_ollama import ChatOllama
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv()

model = ChatOllama(
    model = 'qwen2.5:1.5b',
    num_predict = 256,
    )

class Review(TypedDict):
    summary : str
    sentiment : str
    
structured_model = model.with_structured_output(Review)

response = structured_model.invoke(
    """The hardware is great, but the software feels bloated. There are too many pre-installed apps that I can't remove. Also, the UI looks outdated compared to other brands Hoping for a software update to fix this.""")

print(response)
