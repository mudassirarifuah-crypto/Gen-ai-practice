# ================================
# TOPIC: Exercise — Sequential Chains (Summarize -> Translate)
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_core.prompts import PromptTemplate  # PromptTemplate import

# Chain 1: Summarization
summarize = PromptTemplate(                       # Summarize prompt
    input_variables=["text"],                     # Input variable
    template="Summarize the following: {text}"    # Summarize instruction
)
print("=== SequentialChain: Summarize -> Translate ===")  # Heading
print("Chain 1 - Summarization:")                 # Chain 1 heading
print(f"  Template: {summarize.template}")         # Template print

# Chain 2: Translation
translate = PromptTemplate(                       # Translate prompt
    input_variables=["text"],                     # Input (will be summary)
    template="Translate the following to French: {text}"  # Translate instruction
)
print("Chain 2 - Translation:")                   # Chain 2 heading
print(f"  Template: {translate.template}")         # Template print

# Flow demonstration
print("\n=== Chain Flow ===")                     # Flow heading
sample = "LangChain is a framework for building LLM applications."  # Sample
print(f"Input: {sample}")                          # Input print
s1 = summarize.format(text=sample)                 # Chain 1 format
print(f"Step 1: {s1}")                             # Chain 1 output
s2 = translate.format(text="[summary from step 1]")  # Chain 2 format
print(f"Step 2: {s2}")                             # Chain 2 output

print("\nSimpleSequentialChain chains=[chain1, chain2]")  # Code pattern
print("Chain 1 output -> Chain 2 input")            # Flow explain

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/exercises/exercise_04.py
# =============================================================
