# You may have to run this file, 1. for installing, 2. for actually running the program

from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0',
    task='text-generation',
    pipeline_kwargs=dict(
        temperature=0.5,
        max_new_tokens = 100
    )
)
model = ChatHuggingFace(llm=llm)
user_input = input('Ask any question to TinyLllama Local model:\t')

response = model.invoke(user_input)
print(response.content)
