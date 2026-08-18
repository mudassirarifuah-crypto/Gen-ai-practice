# ================================
# TOPIC: Sequential Chains (Summarize -> Translate)
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.prompts import PromptTemplate  # PromptTemplate import

print("=== Sequential Chains (Summarize -> Translate) ===")  # Heading
print("Do chains ek ke baad ek: Pehle summarize, phir translate")  # Hindi explain
print()                                # Empty line

# Chain 1: Summarize
print("--- Chain 1: Summarization ---") # Chain 1 heading
summarize_prompt = PromptTemplate(       # Summarize template
    input_variables=["text"],            # Input: original text
    template="Summarize the following: {text}"  # Instruction
)
print(f"  Template: {summarize_prompt.template}")  # Print template
print(f"  Input: 'text' -> Output: summary")  # I/O mapping
print()                                  # Empty line

# Chain 2: Translate
print("--- Chain 2: Translation ---")    # Chain 2 heading
translate_prompt = PromptTemplate(       # Translate template
    input_variables=["text"],            # Input: summary from chain 1
    template="Translate the following to French: {text}"  # Instruction
)
print(f"  Template: {translate_prompt.template}")  # Print template
print(f"  Input: 'text' (summary) -> Output: French translation")  # I/O mapping
print()                                  # Empty line

# Flow Demonstration
print("=== Flow Demonstration ===")     # Flow heading
input_text = "LangChain is a framework for building LLM applications. It provides tools for prompt management, chains, memory, and RAG."  # Input

print(f"Input Text: {input_text}")      # Input print
print()                                  # Empty line

print("Step 1: Summarize")              # Step 1
step1 = summarize_prompt.format(text=input_text)  # Format first prompt
print(f"  Prompt: {step1}")             # Print prompt
print()                                  # Empty line

print("Step 2: Translate to French")    # Step 2
step2 = translate_prompt.format(text="[summary from step 1]")  # Format second prompt
print(f"  Prompt: {step2}")             # Print prompt
print()                                  # Empty line

print("Code Pattern:")                  # Code pattern
print("  chain = SimpleSequentialChain(chains=[chain1, chain2])")  # Structure
print("  result = chain.run(input_text)")  # Run command

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/exercises/exercise_04.py
# =============================================================
