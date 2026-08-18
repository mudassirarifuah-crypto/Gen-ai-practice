# ================================
# TOPIC: Exercise — PromptTemplate vs ChatPromptTemplate
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.prompts import PromptTemplate, ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser

# Exercise 1: PromptTemplate use karo
pt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in simple terms."
)
print("PromptTemplate ready!")
formatted_pt = pt.format(topic="Machine Learning")
print(f"PT Output: {formatted_pt}")

# Exercise 2: ChatPromptTemplate use karo
cpt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert teacher."),
    ("human", "Teach me about {topic}")
])
print("ChatPromptTemplate ready!")
messages = cpt.format_messages(topic="Python")
for msg in messages:
    print(f"  {msg.type}: {msg.content}")

print("Difference: PromptTemplate = simple text, ChatPromptTemplate = multi-role")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/exercises/exercise_01.py
# =============================================================
