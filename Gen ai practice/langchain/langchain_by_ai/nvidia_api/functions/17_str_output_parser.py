# ================================
# TOPIC: StrOutputParser
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.output_parsers import StrOutputParser  # StrOutputParser import

print("=== StrOutputParser ===")                     # Heading
parser = StrOutputParser()                           # Parser object banao
print(f"Parser type: {type(parser).__name__}")       # Type print karo

# Usage in LCEL explain karo
print("\nUsage in LCEL:")                            # Usage heading
print("  chain = prompt | llm | parser")             # LCEL chain
print("  result = chain.invoke({'topic': 'AI'})")    # Invoke example
print("  # result is a plain string")                # Output type

# Key features
print("\nKey features:")                             # Features heading
print("  1. LLM ke AIMessage se content extract karta hai")  # Feature 1
print("  2. LCEL mein common final step hai")        # Feature 2
print("  3. Streaming support karta hai")            # Feature 3

print("\nSabse simple parser — sirf text extract karta hai")  # Summary

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/17_str_output_parser.py
# =============================================================
