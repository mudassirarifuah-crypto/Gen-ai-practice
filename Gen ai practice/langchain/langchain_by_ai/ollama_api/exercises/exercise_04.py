"""
Exercise 04 — OLLAMA API
"""

# Available Ollama Models:
# Chat    : mistral:7b, phi3:mini, gemma4:e4b, deepseek-coder:latest, qwen2:0.5b
# Embedding: bge-large:latest, all-minilm:latest
# Default : mistral:7b
# Change model name neeche LLM setup mein

import os                                      # OS module for environment variables
from dotenv import load_dotenv                 # dotenv se .env file load karne ke liye
load_dotenv()                                  # .env file ko load karo

# --- OLLAMA Setup ----------
from langchain_ollama import ChatOllama               # Ollama (local) ka client import karo
llm = ChatOllama(model="mistral:7b")               # Default model change karo yahan

from langchain.prompts import PromptTemplate  # PromptTemplate import karo

# Summarization prompt
summarize_prompt = PromptTemplate(                 # First chain ka prompt
    input_variables=["text"],                      # Input text variable
    template="Summarize the following: {text}"     # Summarize instruction
)
print("=== SequentialChain Setup ===")             # Section heading
print("Chain 1 - Summarization:")                  # First chain description
print(f"  Template: {summarize_prompt.template}")   # Template print karo

# Translation prompt
translate_prompt = PromptTemplate(                 # Second chain ka prompt
    input_variables=["text"],                      # Input text (will be summary)
    template="Translate the following to French: {text}"  # Translation instruction
)
print("Chain 2 - Translation:")                    # Second chain description
print(f"  Template: {translate_prompt.template}")   # Template print karo

# Chain flow demonstration
print("=== Chain Flow ===")                        # Flow heading
input_text = "LangChain is a framework for building LLM applications."  # Sample input
print(f"Input: {input_text}")                      # Input print karo
print("Step 1: Summarize the input text")          # Step 1
formatted_summary = summarize_prompt.format(text=input_text)  # Prompt format karo
print(f"  Prompt: {formatted_summary}")             # Formatted prompt print karo
print("Step 2: Translate the summary to French")   # Step 2
formatted_translate = translate_prompt.format(text="[summary from step 1]")  # Translation prompt
print(f"  Prompt: {formatted_translate}")           # Formatted prompt print karo
print("SimpleSequentialChain chains=[chain1, chain2]")  # Chain structure
print("Output of chain1 becomes input of chain2")   # Flow explanation


# =============================================================
# HOW TO RUN THIS FILE
# =============================================================
# Step 1: Make sure you are in the project root folder:
#         cd langchain_by_ai
# Step 2: Install all packages using UV:
#         uv pip install -r requirements.txt
# Step 3: Add your API key in the .env file:
#         (Ollama runs locally - no API key needed)
# Step 4: Run this file:
#         uv run ollama_api/exercises/exercise_04.py
# Expected Output:
#         Two chains defined with summarization -> translation flow
# =============================================================