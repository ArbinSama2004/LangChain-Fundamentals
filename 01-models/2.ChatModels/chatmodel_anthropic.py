from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model='claude-3-5-sonnet-20241022')

user_input = input('Ask Anthropic Chat Model question\t')

result = model.invoke(user_input)

print(result.content)