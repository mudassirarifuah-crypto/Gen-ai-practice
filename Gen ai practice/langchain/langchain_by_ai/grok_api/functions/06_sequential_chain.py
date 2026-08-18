# ================================
# TOPIC: SequentialChain
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.prompts import PromptTemplate

print("=== SequentialChain ===")
print("SimpleSequentialChain vs SequentialChain:")
print("  Simple: single input/output — ek output agle chain mein jata hai")
print("  Sequential: multiple named I/O — alag-alag variable names")

chain1 = PromptTemplate(
    input_variables=["input_text"],
    template="Summarize: {input_text}"
)
chain2 = PromptTemplate(
    input_variables=["summary"],
    template="Translate this summary: {summary}"
)
print(f"Chain 1: {chain1.template}")
print(f"Chain 2: {chain2.template}")
print("output_key='summary' -> agle chain ka input ban jayega")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/06_sequential_chain.py
# =============================================================
