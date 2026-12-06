# the main noticeable difference is the import, we import ChatOpenAI, which is Base Chat Model.

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-4', temperature=1.5, max_completion_tokens=10)

user_input = input("Ask any question to OpenAI Chat Model\t")
result = model.invoke(user_input)

print(result.content)