# ================================
# TOPIC: SequentialChain with Named Variables
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.prompts import PromptTemplate  # PromptTemplate import

print("=== SequentialChain (Advanced) ===")  # Heading print karo
print("SimpleSequentialChain vs SequentialChain:")  # Comparison heading
print()                                # Empty line

print("SimpleSequentialChain:")         # Simple version explain
print("  - Single input, single output")  # Simple chain ka format
print("  - Chain1 output -> Chain2 input")  # Linear flow
print()                                # Empty line

print("SequentialChain (Advanced):")    # Advanced version explain
print("  - Multiple named input/output variables")  # Named variables
print("  - Har chain ke alag-alag input aur output keys hote hain")  # Hindi explain
print()                                # Empty line

# Example chains with named variables
chain1 = PromptTemplate(                # Chain 1 - summarization
    input_variables=["input_text"],     # Input variable name
    template="Summarize: {input_text}"  # Template
)

chain2 = PromptTemplate(                # Chain 2 - translation
    input_variables=["summary"],        # Input variable (chain1 ka output)
    template="Translate this: {summary}"  # Template
)

print("Chains Configuration:")          # Config heading
print("  Chain 1: input='input_text' -> output='summary'")  # Chain 1 mapping
print("  Chain 2: input='summary' -> output='translated_summary'")  # Chain 2 mapping
print()                                # Empty line

print("SequentialChain mein output_key aur input_variables map kar sakte hain")  # Hindi tip
print("Isse complex pipelines bana sakte hain multiple chains ke saath")  # Benefit

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/06_sequential_chain.py
# =============================================================
