# ================================
# TOPIC: initialize_agent Factory Function
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_classic.agents import initialize_agent, Tool, AgentType  # Agent imports

# Ek tool define karo
def count_words(text: str) -> str:                   # Word count function
    return f"Word count: {len(text.split())}"        # Result return

tools = [                                            # Tools ki list
    Tool(name="WordCounter", func=count_words, description="Counts words in a text string.")  # Tool
]

print("=== initialize_agent ===")                    # Heading
print("Agent Factory Function — agent banane ka helper")  # Hindi explain
print(f"Tools configured: {len(tools)}")             # Tools count

# Available agent types
print("\nAvailable Agent Types:")                    # Agent types heading
print("  1. ZERO_SHOT_REACT_DESCRIPTION — sabse common")  # Type 1
print("  2. CHAT_CONVERSATIONAL_REACT_DESCRIPTION — chat ke liye")  # Type 2
print("  3. STRUCTURED_CHAT_ZERO_SHOT — multi-input tools ke liye")  # Type 3
print("  4. OPENAI_FUNCTIONS — function calling ke liye")  # Type 4

print("\nUsage pattern:")                            # Usage heading
print("  agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION)")  # Pattern
print("Agent runtime par decide karta hai ki kaunsa tool use karna hai")  # Explain

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/11_initialize_agent.py
# =============================================================
