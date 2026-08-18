# ================================
# TOPIC: Exercise — Sequential Chains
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
    template="Summarize the following: {text}"
)
print("=== SequentialChain Setup ===")
print("Chain 1 — Summarization:")
print(f"  {summarize.template}")

# Chain 2: Translate
translate = PromptTemplate(
    input_variables=["text"],
    template="Translate the following to French: {text}"
)
print("Chain 2 — Translation:")
print(f"  {translate.template}")

# Flow demonstration
print("\n=== Chain Flow ===")
input_text = "LangChain is a framework for building LLM applications."
print(f"Input: {input_text}")
print("Step 1: Summarize input text")
print("Step 2: Translate summary to French")
print("SimpleSequentialChain: chains=[chain1, chain2]")
print("Chain1 output -> Chain2 input")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/exercises/exercise_04.py
# =============================================================
