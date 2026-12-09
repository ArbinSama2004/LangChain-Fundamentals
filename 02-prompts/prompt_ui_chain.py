"""
This file is completely similar to prompt_ui.py, instead concept of chain is used to show the benefit of using PromptTemplate over f-string.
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

# selectbox to create dropdown
paper_input = st.selectbox(
    "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"])

style_input = st.selectbox(
    "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"])

length_input = st.selectbox(
    "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"])

# load the template
template = load_prompt('template.json')

# create the button and when user clicks it model gets invoked and response is displayed on the browser/ streamlit interface
if st.button('Summarize'):
    chain = template | model
    result = chain.invole({
        'paper_input' : paper_input,
        'style_input' : style_input,
        'length_input': length_input
    })
    # show the response of the model as text
    st.write(result.content)