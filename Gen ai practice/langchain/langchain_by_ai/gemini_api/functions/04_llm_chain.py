# ================================
# TOPIC: LLMChain Concept
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.prompts import PromptTemplate  # PromptTemplate import

print("=== LLMChain ===")              # Heading print karo
print("LLMChain = PromptTemplate + LLM")  # LLMChain ka basic formula
print()                                # Empty line

# Prompt template banao
template = PromptTemplate(              # PromptTemplate object
    input_variables=["topic"],          # Variable define karo
    template="Explain {topic} in simple words."  # Template string
)

# Template format karo (manual)
formatted = template.format(topic="Machine Learning")  # Variable set karo
print("Manual Template Formatting:")    # Heading
print(f"  Template: {template.template}")  # Template print
print(f"  Formatted: {formatted}")      # Output print
print()                                # Empty line

print("LLMChain ka use kaise karein:")  # Usage pattern
print("  from langchain.chains import LLMChain")  # Import statement
print("  chain = LLMChain(llm=llm, prompt=template)")  # Chain banao
print("  result = chain.run(topic='ML')")  # Chain run karo
print()                                # Empty line

print("Note: LLMChain classic approach hai, ab LCEL zyada use hota hai")  # Note

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/04_llm_chain.py
# =============================================================
