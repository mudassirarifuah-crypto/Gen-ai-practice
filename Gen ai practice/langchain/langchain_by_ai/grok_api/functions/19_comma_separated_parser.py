# ================================
# TOPIC: CommaSeparatedListOutputParser
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.output_parsers import CommaSeparatedListOutputParser

print("=== CommaSeparatedListOutputParser ===")
parser = CommaSeparatedListOutputParser()
print(f"Parser type: {type(parser).__name__}")

# Test: comma-separated string ko list mein badalna
sample = "apple, banana, orange, grape"
parsed = parser.parse(sample)
print(f"Input: '{sample}'")
print(f"Output: {parsed}")
print(f"Type: {type(parsed)} — list")
print(f"Items: {len(parsed)}")
print()
print("Useful for: list generation, bullet points, item extraction")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/19_comma_separated_parser.py
# =============================================================
