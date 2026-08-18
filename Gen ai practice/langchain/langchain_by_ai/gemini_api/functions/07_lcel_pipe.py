# ================================
# TOPIC: LCEL Pipe Operator with Parsers
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate import
from langchain_core.output_parsers import StrOutputParser  # String parser import
from langchain.output_parsers import CommaSeparatedListOutputParser  # List parser import

print("=== LCEL Pipe Operator (|) ===") # Heading print karo
print("LCEL = LangChain Expression Language")  # Full form
print("Pipe (|) operator se components ko jodte hain")  # Hindi explain
print()                                # Empty line

# --- Example 1: StrOutputParser ---
print("--- Example 1: StrOutputParser ---")  # Example 1 heading
prompt_1 = ChatPromptTemplate.from_template(  # Prompt banao
    "Tell me a short story about {topic}"  # Template
)
parser_1 = StrOutputParser()             # String parser banao

print("Chain structure:")               # Structure heading
print("  prompt | llm | parser")        # LCEL pipe pattern
print(f"  Prompt: {prompt_1}")          # Print prompt
print(f"  Parser: {type(parser_1).__name__}")  # Print parser type
print("  Output: string (plain text)") # Output type
print()                                # Empty line

# --- Example 2: CommaSeparatedListOutputParser ---
print("--- Example 2: CommaSeparatedListOutputParser ---")  # Example 2 heading
parser_2 = CommaSeparatedListOutputParser()  # List parser banao

print(f"  Parser: {type(parser_2).__name__}")  # Print parser type
print("  Output: list of strings")      # Output type
print()                                # Empty line

print("LCEL Benefits:")                # Benefits heading
print("  - Simple pipe (|) syntax")     # Benefit 1
print("  - Streaming support")           # Benefit 2
print("  - Type-safe output")           # Benefit 3
print("  - Easy to compose")            # Benefit 4

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/07_lcel_pipe.py
# =============================================================
