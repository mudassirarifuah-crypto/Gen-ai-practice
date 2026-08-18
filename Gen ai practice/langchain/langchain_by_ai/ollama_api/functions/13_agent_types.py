"""
13 Agent Types — OLLAMA API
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

from langchain.agents import AgentType  # AgentType enum import karo

print("=== AgentType Enum ===")
print("Available agent strategies:")

agent_types = [
    ("ZERO_SHOT_REACT_DESCRIPTION", "Basic ReAct agent. Sabse common. Tool descriptions read karta hai."),
    ("REACT_DOCSTORE", "ReAct with document store. For search+Q&A tasks."),
    ("SELF_ASK_WITH_SEARCH", "Self-ask with search. Follow-up questions poochta hai."),
    ("CONVERSATIONAL_REACT_DESCRIPTION", "Conversational ReAct. Memory ke saath chat ke liye."),
    ("CHAT_ZERO_SHOT_REACT_DESCRIPTION", "Chat model version of ZERO_SHOT_REACT."),
    ("CHAT_CONVERSATIONAL_REACT_DESCRIPTION", "Chat model conversational. Multi-turn conversations ke liye."),
    ("STRUCTURED_CHAT_ZERO_SHOT", "Structured multi-input tools ke liye."),
    ("OPENAI_FUNCTIONS", "OpenAI function calling. GPT-4 ke saath best."),
    ("OPENAI_MULTI_FUNCTIONS", "Multiple functions ek saath call kar sakta hai."),
]

for name, desc in agent_types:
    print(f"  - {name}")
    print(f"    {desc}")
    print()

print("Most common: ZERO_SHOT_REACT_DESCRIPTION")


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
#         uv run ollama_api/functions/13_agent_types.py
# Expected Output:
#         All agent types listed with descriptions
# =============================================================