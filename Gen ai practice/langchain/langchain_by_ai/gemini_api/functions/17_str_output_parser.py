# ================================
# TOPIC: StrOutputParser
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.output_parsers import StrOutputParser  # StrOutputParser import

print("=== StrOutputParser ===")       # Heading print karo
print("StrOutputParser LLM ke response mein se text extract karta hai")  # Hindi explain
print()                                # Empty line

# Parser object banao
parser = StrOutputParser()              # Parser create
print(f"Parser type: {type(parser).__name__}")  # Type print
print(f"Parser object: {parser}")       # Object print
print()                                # Empty line

print("Kya karta hai StrOutputParser?") # What it does
print("  LLM invoke karne par AIMessage return hota hai")  # Context
print("  AIMessage mein .content field hoti hai")  # Content field
print("  StrOutputParser yeh content extract karta hai")  # What parser does
print()                                # Empty line

print("Usage in LCEL:")                # LCEL usage
print("  chain = prompt | llm | parser")  # Chain structure
print("  result = chain.invoke({'topic': 'AI'})")  # Invoke command
print("  # result is a plain string")  # Output type
print()                                # Empty line

print("Key Features:")                 # Features heading
print("  1. AIMessage se content extract karta hai")  # Feature 1
print("  2. LCEL mein common final step hai")  # Feature 2
print("  3. Streaming support karta hai")  # Feature 3
print("  4. Sabse simple parser hai")  # Feature 4
print()                                # Empty line

print("StrOutputParser beginners ke liye best parser hai")  # Recommendation

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/17_str_output_parser.py
# =============================================================
