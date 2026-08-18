# ================================
# TOPIC: SimpleSequentialChain
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.prompts import PromptTemplate

# Chain 1: Summarize
summarize = PromptTemplate(
    input_variables=["text"],
    template="Summarize this: {text}"
)

# Chain 2: Translate
translate = PromptTemplate(
    input_variables=["text"],
    template="Translate to Hindi: {text}"
)

print("=== SimpleSequentialChain ===")
print("Chain 1: Summarize")
print(f"  {summarize.template}")
print("Chain 2: Translate")
print(f"  {translate.template}")
print()
input_text = "LangChain is an amazing framework"
print(f"Input: {input_text}")
print("Flow: Chain1 output -> Chain2 input")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/05_simple_sequential_chain.py
# =============================================================
