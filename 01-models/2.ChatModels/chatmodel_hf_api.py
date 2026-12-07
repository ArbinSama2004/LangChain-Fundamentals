from dotenv import load_dotenv
# import HuggingFaceEndpoint to use HuggingFace Model using API
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

load_dotenv()

llm = HuggingFaceEndpoint(
    # pass model you want to use in repo_id
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    # set task that your model will perform
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("Hi")
print(result.content)

# Output: (402) Hugging Face Inference Providers no longer offer free included credits on free accounts. Any call through HuggingFaceEndpoint now requires either pre-paid compute credits or a paid PRO subscription ($9/month, which includes $2/month in credits), causing free accounts to receive an HTTP 402 Payment Required error.
