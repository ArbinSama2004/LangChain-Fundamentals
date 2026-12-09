"""
This python script is used to showcase the concept of prompt, showcase the benefit of using PromptTemplate over f-string, in this code below, I have implemented the concept of dynamic prompt.
"""

from langchain_ollama import ChatOllama
import streamlit as st
from langchain_core.prompts import load_prompt

# add header in our website
st.header('Research Tool') 

model = ChatOllama(
    model = 'qwen2.5:1.5b',
    temperature= 1,
    num_predict=256
)

# selectbox creates dropdown
paper_input = st.selectbox(
    "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"])

style_input = st.selectbox(
    "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"])

length_input = st.selectbox(
    "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"])

# load the template
template = load_prompt('template.json')

# create prompt
prompt = template.invoke({
    'paper_input' : paper_input,
    'style_input' : style_input,
    'length_input': length_input
    })

# create the button and when user clicks it model gets invoked and response is displayed on the browser/ streamlit interface
if st.button('Summarize'):
    result = model.invoke(prompt)
    # show the response of the model as text
    st.write(result.content)