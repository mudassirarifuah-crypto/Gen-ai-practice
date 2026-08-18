# ================================
# TOPIC: Agent Types List
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.agents import AgentType  # AgentType enum import

print("=== Agent Types in LangChain ===")  # Heading print karo
print("AgentType enum mein sabhi available agent strategies hain")  # Hindi explain
print()                                # Empty line

# All agent types with descriptions
agent_types = [                         # Agent types ki list
    ("ZERO_SHOT_REACT_DESCRIPTION",     # Most common
     "Basic ReAct agent. Sabse zyada use hota hai. Tool descriptions read karta hai."),
    ("REACT_DOCSTORE",                  # Document store agent
     "ReAct with document store. Search + Q&A tasks ke liye."),
    ("SELF_ASK_WITH_SEARCH",            # Self-ask agent
     "Self-ask with search. Follow-up questions poochta hai."),
    ("CONVERSATIONAL_REACT_DESCRIPTION",  # Conversational
     "Conversational ReAct. Memory ke saath chat applications ke liye."),
    ("CHAT_ZERO_SHOT_REACT_DESCRIPTION",  # Chat version
     "Chat model version of ZERO_SHOT_REACT_DESCRIPTION."),
    ("CHAT_CONVERSATIONAL_REACT_DESCRIPTION",  # Chat conversational
     "Chat model conversational. Multi-turn conversations ke liye."),
    ("STRUCTURED_CHAT_ZERO_SHOT",       # Structured tools
     "Structured multi-input tools ke liye (advanced)."),
    ("OPENAI_FUNCTIONS",                # OpenAI functions
     "OpenAI function calling. GPT models ke saath best."),
    ("OPENAI_MULTI_FUNCTIONS",          # Multi functions
     "Multiple functions ek saath call kar sakta hai."),
]

for name, desc in agent_types:          # Har agent type print
    print(f"  - {name}")                # Name print
    print(f"    {desc}")                # Description print
    print()                            # Empty line

print("Most Common: ZERO_SHOT_REACT_DESCRIPTION")  # Recommendation
print("AgentType.ZERO_SHOT_REACT_DESCRIPTION sabke liye kaam karta hai")  # Hindi tip

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/13_agent_types.py
# =============================================================
