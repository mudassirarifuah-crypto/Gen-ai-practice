"""
06 Agents Tools — OLLAMA API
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

from langchain.agents import initialize_agent, Tool, AgentType  # Agent classes import karo
from langchain.tools import tool                     # Tool decorator import karo

# Custom tool function define karo
def word_count(text: str) -> str:                    # Word count function
    count = len(text.split())                        # Words count karo
    return f"The text has {count} words."            # Result return karo

# Tool object banao
tools = [                                            # Tools ki list
    Tool(                                            # Tool object
        name="WordCounter",                          # Tool ka naam
        func=word_count,                             # Tool ka function
        description="Counts the number of words in a given text. Input: a string of text."  # Description
    ),
    Tool(                                            # Second tool
        name="CharCounter",                          # Character counter tool
        func=lambda text: str(len(text)),            # Character count function
        description="Counts the number of characters in a text string."  # Description
    )
]

print("=== Custom Tools Created ===")                # Heading print karo
for t in tools:                                      # Har tool ke liye
    print(f"Tool: {t.name}")                         # Tool name print karo
    print(f"  Description: {t.description}")          # Tool description print karo

# Agent initialization
print("\n=== Agent Initialization ===")              # Agent section heading
print("Agent type: ZERO_SHOT_REACT_DESCRIPTION")     # Agent type batayein
print("Agent decision cycle: Thought -> Action -> Observation")  # ReAct pattern explain karo
print("\nAgent ready with 2 tools: WordCounter, CharCounter")  # Summary

# Manual tool test
test_text = "The quick brown fox"                    # Test text
result = word_count(test_text)                       # Tool ko manually test karo
print(f"\nManual test - WordCount('{test_text}'): {result}")  # Result print karo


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
#         uv run ollama_api/lectures/06_agents_tools.py
# Expected Output:
#         Custom tools created and agent initialization explained
# =============================================================