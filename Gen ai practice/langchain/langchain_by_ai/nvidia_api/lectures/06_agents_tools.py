# ================================
# TOPIC: Agents & Tools
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_classic.agents import Tool  # Tool class import karo

# Custom tool function banate hain
def word_count(text: str) -> str:                    # Word count function
    count = len(text.split())                        # Words count karo
    return f"The text has {count} words."            # Result return karo

def char_count(text: str) -> str:                    # Char count function
    return f"The text has {len(text)} characters."   # Result return karo

# Tools create karo
tools = [                                            # Tools ki list
    Tool(                                            # First tool
        name="WordCounter",                          # Tool ka naam
        func=word_count,                             # Tool ka function
        description="Counts words in a text string."  # Description — LLM ise padhta hai
    ),
    Tool(                                            # Second tool
        name="CharCounter",                          # Tool ka naam
        func=char_count,                             # Tool ka function
        description="Counts characters in a text string."  # Description
    )
]

print("=== Tools Created ===")                       # Heading
for t in tools:                                      # Har tool print karo
    print(f"Tool: {t.name} — {t.description}")       # Name + description

print("\n=== Agent Concept ===")                     # Agent section
print("Agent tool select karta hai based on description")  # Agent explain
print("Agent cycle: Thought -> Action -> Observation")  # ReAct pattern

# Manual tool test
test = "The quick brown fox"                         # Test text
print(f"\nManual test: word_count('{test}') -> {word_count(test)}")  # Test result

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/lectures/06_agents_tools.py
# =============================================================
