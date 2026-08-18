# ================================
# TOPIC: PromptTemplate
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

# PromptTemplate kya hai?
# Yeh ek "saancha" (template) hai jismein hum variables daal sakte hain
# Jaise: "X kya hota hai?" → X ki jagah kuch bhi daal do

import os                              # OS module — environment variables ke liye
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.prompts import PromptTemplate  # Template banane ka tool import karo

# Step 1: Ek simple template banao
template = PromptTemplate(
    input_variables=["topic"],         # Yeh variable {topic} prompt mein jayega
    template="{topic} kya hota hai?"   # Actual template — jahan variable replace hoga
)

# Step 2: Template ko fill karo (variable ki jagah value daalo)
filled = template.format(topic="Python")  # {topic} ki jagah "Python" aa jayega
print(filled)                              # Result: "Python kya hota hai?"

# Ab do variables ke saath try karo
blog_template = PromptTemplate(
    input_variables=["topic", "tone"], # Do variables ek saath
    template="""Write a 3-sentence blog about {topic}.
Use a {tone} tone."""
)

# Dono variables fill karo
blog_filled = blog_template.format(topic="AI", tone="funny")
print("---")
print(blog_filled)                     # Dono variables replace ho jayenge

# =============================================================
# HOW TO RUN
# =============================================================
# Step 1: cd langchain_by_ai
# Step 2: uv pip install -r requirements.txt
# Step 3: GROQ_API_KEY apni .env file mein daalo
# Step 4: uv run grok_api/lectures/02_prompt_template.py
# Expected Output: "Python kya hota hai?" + blog template
# =============================================================
