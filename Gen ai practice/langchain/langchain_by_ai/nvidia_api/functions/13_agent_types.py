# ================================
# TOPIC: Agent Types
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_classic.agents import AgentType  # AgentType enum import karo

print("=== AgentType Enum ===")                    # Heading
print("Available agent strategies:")                # Subheading

# Saare agent types ki list
agents = [                                          # Agent types list
    ("ZERO_SHOT_REACT_DESCRIPTION", "Basic ReAct agent. Sabse common."),  # Most common
    ("REACT_DOCSTORE", "ReAct with document store. Search tasks ke liye."),  # Doc search
    ("SELF_ASK_WITH_SEARCH", "Self-ask with search. Follow-up questions poochta hai."),  # Self-ask
    ("CONVERSATIONAL_REACT_DESCRIPTION", "Conversational ReAct. Chat bots ke liye."),  # Chat
    ("CHAT_ZERO_SHOT_REACT_DESCRIPTION", "Chat model version of ZERO_SHOT_REACT."),  # Chat version
    ("CHAT_CONVERSATIONAL_REACT_DESCRIPTION", "Chat conversational. Multi-turn chats."),  # Multi-turn
    ("STRUCTURED_CHAT_ZERO_SHOT", "Structured multi-input tools ke liye."),  # Structured
    ("OPENAI_FUNCTIONS", "OpenAI function calling. GPT-4 ke saath best."),  # OpenAI
    ("OPENAI_MULTI_FUNCTIONS", "Multiple functions ek saath call kare."),  # Multi functions
]

for name, desc in agents:                            # Har type print karo
    print(f"  - {name}")                             # Name print
    print(f"    {desc}")                             # Description print
    print()                                          # Blank line

print("Most commonly used: ZERO_SHOT_REACT_DESCRIPTION")  # Recommendation

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/13_agent_types.py
# =============================================================
