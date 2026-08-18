# ================================
# TOPIC: SimpleSequentialChain - Two Chains in Sequence
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.prompts import PromptTemplate  # PromptTemplate import

print("=== SimpleSequentialChain ===") # Heading print karo
print("Do chains ek ke baad ek chalti hain")  # Hindi explanation
print("Chain1 ka output Chain2 ka input ban jata hai")  # Flow explain
print()                                # Empty line

# Chain 1: Summarize
chain1_template = PromptTemplate(       # Pehla chain - summarization
    input_variables=["text"],           # Input variable
    template="Summarize this: {text}"   # Template
)

# Chain 2: Translate
chain2_template = PromptTemplate(       # Dusra chain - translation
    input_variables=["text"],           # Input variable (previous chain ka output)
    template="Translate to Hindi: {text}"  # Template
)

print("Chain 1 (Summarize):")           # Chain 1 info
print(f"  Template: {chain1_template.template}")  # Template print
print()                                # Empty line

print("Chain 2 (Translate):")           # Chain 2 info
print(f"  Template: {chain2_template.template}")  # Template print
print()                                # Empty line

# Flow demonstration
input_text = "LangChain is an amazing framework for building LLM applications"  # Sample
print("Flow Demonstration:")            # Flow heading
print(f"  Input: {input_text}")         # Input print
summarized = chain1_template.format(text=input_text)  # Step 1 prompt
print(f"  Step 1 (Summarize): {summarized}")  # After chain 1
translated = chain2_template.format(text="[summary from step 1]")  # Step 2 prompt
print(f"  Step 2 (Translate): {translated}")  # After chain 2
print()                                # Empty line

print("Code pattern:")                  # Code pattern
print("  chain = SimpleSequentialChain(chains=[chain1, chain2])")  # Usage
print("  result = chain.run(input_text)")  # Run command

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/05_simple_sequential_chain.py
# =============================================================
