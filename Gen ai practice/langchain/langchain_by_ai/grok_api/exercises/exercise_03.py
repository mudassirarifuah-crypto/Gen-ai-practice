# ================================
# TOPIC: Exercise — LCEL Chain Setup
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser

# Prompt template
prompt = ChatPromptTemplate.from_template(
    "Summarize this in one sentence: {text}"
)

print("=== LCEL Chain Setup ===")
print("Chain components:")
print("  1. prompt = ChatPromptTemplate")
print("  2. llm = ChatGroq")
print("  3. parser = StrOutputParser")
print()
print("Chain structure: prompt | llm | parser")
print()

# Parser example
parser = StrOutputParser()
sample_text = "LangChain is a framework for building LLM applications."
print(f"Sample input: {sample_text}")
print(f"Parser ready: {type(parser).__name__}")
print("LCEL invoke karega: prompt -> llm -> parser")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/exercises/exercise_03.py
# =============================================================
