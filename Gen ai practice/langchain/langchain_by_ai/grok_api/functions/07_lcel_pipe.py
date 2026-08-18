# ================================
# TOPIC: LCEL Pipe (|)
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser, CommaSeparatedListOutputParser

print("=== LCEL Pipe Operator (|) ===")
print("Modern tarika hai chains banane ka")

# Example 1: String output
prompt = ChatPromptTemplate.from_template("Tell me a short story about {topic}")
parser = StrOutputParser()
print("Example 1 — StrOutputParser:")
print("  prompt | llm | parser")
print("  result = chain.invoke({'topic': 'AI'})")

# Example 2: List output
list_parser = CommaSeparatedListOutputParser()
print("Example 2 — List Parser:")
print("  Comma-separated output ko list mein badalta hai")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/07_lcel_pipe.py
# =============================================================
