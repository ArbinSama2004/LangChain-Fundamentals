# LangChain Practice & Components

Hands-on code implementations, exercises, and notes.

## Topics Covered
- **Models:** LLMs, ChatModels, and Embedding Models (OpenAI, Hugging Face, Gemini, Groq, Anthropic)
- **Prompts:** Prompt templates, dynamic prompting, and message history
- **Structured Output:** Pydantic, TypedDict, and JSON schema parsing
- **Chains & Runnables:** Sequential, parallel, and conditional chains using LCEL
- **RAG (Retrieval-Augmented Generation):** Document loaders, text splitters, vector stores, and retrievers
- **Agents & Tools:** Building autonomous tool-calling agents

## Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/ArbinSama2004/LangChain-Fundamentals.git
   cd LangChain-Fundamentals
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create `.env` file in the root directory and add your API keys:
   ```bash
   cp -n .env.example .env
   ```
4. To run python script such as 02-prompts/prompt_ui.py, 02-prompts/prompt_ui_chain.py or scripts that have streamlit:
   ```bash
   streamlit run file_path
   ```