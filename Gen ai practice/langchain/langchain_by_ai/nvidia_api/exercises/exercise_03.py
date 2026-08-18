# ================================
# TOPIC: Exercise — LCEL Chain Components
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_core.prompts import ChatPromptTemplate  # ChatPromptTemplate import
from langchain_core.output_parsers import StrOutputParser  # Output parser import

# Prompt template banao
prompt = ChatPromptTemplate.from_template(          # Prompt banao
    "Summarize this in one sentence: {text}"        # Template with text variable
)

print("=== LCEL Chain Components ===")             # Heading
print("Chain components:")                         # Components heading
print("  1. prompt = ChatPromptTemplate")           # Component 1
print("  2. llm = ChatNVIDIA (NVIDIA model)")      # Component 2
print("  3. parser = StrOutputParser")              # Component 3

# LCEL structure
print("\nChain structure:")                        # Structure heading
print("  prompt | llm | parser")                   # LCEL pipe

# Parser example
parser = StrOutputParser()                         # Parser banao
sample = "LangChain is a framework for building LLM applications."  # Sample text
print(f"\nSample input text: {sample}")            # Input print
print(f"Parser ready: {type(parser).__name__}")    # Parser type
print("LCEL chain invoke karega: prompt -> llm -> parser")  # Flow
print("Output: parsed string response from LLM")    # Expected output

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/exercises/exercise_03.py
# =============================================================
