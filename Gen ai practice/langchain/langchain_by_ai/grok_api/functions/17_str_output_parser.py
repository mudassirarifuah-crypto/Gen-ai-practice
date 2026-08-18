# ================================
# TOPIC: StrOutputParser
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.schema.output_parser import StrOutputParser

print("=== StrOutputParser ===")
parser = StrOutputParser()
print(f"Parser type: {type(parser).__name__}")
print()
print("Usage in LCEL:")
print("  chain = prompt | llm | parser")
print("  result = chain.invoke({'topic': 'AI'})")
print("  # result is a plain string")
print()
print("Features:")
print("  1. LLM ke AIMessage se text extract karta hai")
print("  2. LCEL mein final step hota hai")
print("  3. Streaming support karta hai")
print("Sabse simple parser — sirf text extract karta hai")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/17_str_output_parser.py
# =============================================================
