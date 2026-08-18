# ================================
# TOPIC: Chains & LCEL
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

# Chain kya hai?
# Chain ka matlab hai do cheezein jodna: prompt + LLM
# LCEL — chain banane ka naya aur aasan tarika

import os                              # OS module — environment variables ke liye
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_groq import ChatGroq    # Groq API ka client
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.prompts import ChatPromptTemplate       # Chat prompt ke liye
from langchain.schema.output_parser import StrOutputParser  # Output ko text mein convert karega

# LCEL chain — pipe operator (|) ka use karta hai
prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in one sentence."
)

parser = StrOutputParser()               # LLM ke output ko string mein badlega

print("=== LCEL Chain Setup ===")
print("Chain components:")
print("  1. prompt = ChatPromptTemplate")
print("  2. llm = ChatGroq (LLM)")
print("  3. parser = StrOutputParser")
print()
print("Chain structure: prompt | llm | parser")
print("To call the chain:")
print("  chain.invoke({'topic': 'AI'})")
print()

print(f"Parser ready: {type(parser).__name__}")

# =============================================================
# HOW TO RUN
# =============================================================
# Step 1: cd langchain_by_ai
# Step 2: uv pip install -r requirements.txt
# Step 3: GROQ_API_KEY apni .env file mein daalo
# Step 4: uv run grok_api/lectures/04_chains_lcel.py
# Expected Output: LCEL chain components aur structure print hoga
# =============================================================
