# ================================
# TOPIC: CommaSeparatedListOutputParser
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.output_parsers import CommaSeparatedListOutputParser  # List parser import

print("=== CommaSeparatedListOutputParser ===")  # Heading print karo
print("Yeh parser comma-separated text ko list mein convert karta hai")  # Hindi explain
print()                                # Empty line

# Parser object banao
parser = CommaSeparatedListOutputParser()  # List parser create
print(f"Parser type: {type(parser).__name__}")  # Type print

# Format instructions
instructions = parser.get_format_instructions()  # Format instructions
print(f"Format instructions: {instructions}")  # Instructions print
print()                                # Empty line

# Test the parser
sample = "apple, banana, orange, grape"  # Sample input
parsed = parser.parse(sample)           # Parse karo
print(f"Sample input: '{sample}'")      # Input print
print(f"Parsed output: {parsed}")       # Output print
print(f"Output type: {type(parsed)}")  # Type print
print(f"List length: {len(parsed)} items")  # Length print
print()                                # Empty line

# Another test
sample_2 = "Python, JavaScript, Go, Rust, C++"  # Another sample
parsed_2 = parser.parse(sample_2)       # Parse karo
print(f"Sample input: '{sample_2}'")    # Input print
print(f"Parsed output: {parsed_2}")     # Output print
print()                                # Empty line

print("Use Cases:")                     # Use cases heading
print("  - Bullet points generate karna")  # Use case 1
print("  - Item lists extract karna")    # Use case 2
print("  - Tags ya keywords extract karna")  # Use case 3

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/19_comma_separated_parser.py
# =============================================================
