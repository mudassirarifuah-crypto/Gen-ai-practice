"""
04 Chains Lcel — OLLAMA API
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

from langchain.prompts import PromptTemplate, ChatPromptTemplate  # Prompt classes import karo
from langchain.schema.output_parser import StrOutputParser  # Output parser import karo

# --- Classic LLMChain approach ---
print("=== Classic LLMChain Approach ===")         # Section heading print karo
template = PromptTemplate(                         # Prompt template banao
    input_variables=["topic"],                     # Input variable define karo
    template="Explain {topic} in one sentence."    # Template string
)
# Note: Classic LLMChain uses llm=llm parameter, example below:
# chain = LLMChain(llm=llm, prompt=template)
# result = chain.run(topic="RAG")
print("LLMChain creates: prompt + model combination")  # LLMChain ka concept explain karo
formatted = template.format(topic="RAG")              # Template ko manually format karo
print(f"Template output: {formatted}")                # Formatted template print karo

print("\n=== Modern LCEL Approach ===")              # LCEL section heading

# LCEL chain banane ka tarika
prompt = ChatPromptTemplate.from_template(           # ChatPromptTemplate banao
    "Explain {topic} in one sentence."               # Template string
)
# LCEL chain: prompt | llm | parser
# Yeh pipe operator (|) se components ko jodta hai
print("LCEL chain structure: prompt | llm | parser")  # LCEL structure explain karo
print("LCEL streaming aur composition support karta hai")  # LCEL benefits
print("\nLCEL is the modern preferred approach for new code")  # Recommendation

# StrOutputParser example
parser = StrOutputParser()                           # String output parser banao
print(f"StrOutputParser ready: {parser}")            # Parser confirmation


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
#         uv run ollama_api/lectures/04_chains_lcel.py
# Expected Output:
#         Comparison of classic LLMChain vs modern LCEL approach
# =============================================================