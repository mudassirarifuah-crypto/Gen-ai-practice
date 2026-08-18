# ================================
# TOPIC: CommaSeparatedListOutputParser
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.output_parsers import CommaSeparatedListOutputParser  # Parser import

print("=== CommaSeparatedListOutputParser ===")      # Heading
parser = CommaSeparatedListOutputParser()             # Parser object banao
print(f"Parser type: {type(parser).__name__}")       # Type print karo

# Format instructions
instructions = parser.get_format_instructions()      # Format instructions
print(f"Format instructions: {instructions}")         # Instructions print

# Parse karo sample string ko
sample = "apple, banana, orange, grape"              # Sample comma-separated string
parsed = parser.parse(sample)                        # Parse karo
print(f"\nSample input: '{sample}'")                 # Input print
print(f"Parsed output: {parsed}")                    # Output list
print(f"Output type: {type(parsed)}")                # Type check
print(f"List length: {len(parsed)} items")           # Length

print("\nUseful for: list generation, bullet points, item extraction")  # Use cases

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/19_comma_separated_parser.py
# =============================================================
