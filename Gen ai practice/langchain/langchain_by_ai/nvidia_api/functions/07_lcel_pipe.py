# ================================
# TOPIC: LCEL Pipe Operator
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_core.prompts import ChatPromptTemplate  # ChatPromptTemplate import
from langchain_core.output_parsers import StrOutputParser  # Str parser import
from langchain_core.output_parsers import CommaSeparatedListOutputParser  # List parser import

print("=== LCEL Pipe Operator (|) ===")             # Heading
print("Modern tarika hai chains banane ka")          # Hindi intro

# Example 1: StrOutputParser ke saath
prompt = ChatPromptTemplate.from_template(          # Prompt banao
    "Tell me a short story about {topic}"           # Template string
)
parser1 = StrOutputParser()                         # String parser banao
print("\nExample 1 — StrOutputParser:")             # Example 1 heading
print("  prompt | llm | parser")                    # LCEL chain
print("  invoke({'topic': 'AI'}) -> string output") # Usage

# Example 2: CommaSeparatedListOutputParser
parser2 = CommaSeparatedListOutputParser()           # List parser banao
print("\nExample 2 — List Parser:")                  # Example 2 heading
print(f"  Parser: {type(parser2).__name__}")         # Parser type
print("  Comma-separated text ko list mein convert karta hai")  # Explain

print("\nLCEL benefits: streaming, composable, type-safe")  # Benefits
print("Yeh recommended approach hai new code ke liye")  # Recommendation

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/07_lcel_pipe.py
# =============================================================
