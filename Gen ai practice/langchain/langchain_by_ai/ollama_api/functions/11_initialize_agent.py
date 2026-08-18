"""
11 Initialize Agent — OLLAMA API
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

from langchain.agents import initialize_agent, Tool, AgentType

def get_word_count(text: str) -> str:
    return f"Word count: {len(text.split())}"

tools = [
    Tool(
        name="WordCounter",
        func=get_word_count,
        description="Counts words in a text string."
    )
]

print("=== initialize_agent ===")
print("Agent Factory Function")
print(f"Tools configured: {len(tools)}")

print("Available Agent Types:")
print("  1. ZERO_SHOT_REACT_DESCRIPTION")
print("  2. CHAT_CONVERSATIONAL_REACT_DESCRIPTION")
print("  3. STRUCTURED_CHAT_ZERO_SHOT")
print("  4. OPENAI_FUNCTIONS")

print("Agent Pattern: initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION)")
print("Agent runtime par decide karta hai ki kaunsa tool use karna hai")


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
#         uv run ollama_api/functions/11_initialize_agent.py
# Expected Output:
#         Agent initialization explained with tool and agent types
# =============================================================