"""
Generator script — produces all 128 .py files for langchain_by_ai project.
Run once: python generate_all.py
"""

import os

BASE = r"D:\Gen ai practice\langchain_by_ai"

API_CONFIGS = {
    "grok_api": {
        "imports": "from langchain_groq import ChatGroq                   # Groq API ka client import karo",
        "llm_setup": 'llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROK_API_KEY"))  # Groq LLM object banao',
        "env_key": "GROK_API_KEY",
    },
    "gemini_api": {
        "imports": "from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client import karo",
        "llm_setup": 'llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # Gemini LLM object banao',
        "env_key": "GEMINI_API_KEY",
    },
    "ollama_api": {
        "imports": "from langchain_ollama import ChatOllama               # Ollama (local) ka client import karo",
        "llm_setup": 'llm = ChatOllama(model="llama3")                    # Local Ollama LLM object banao',
        "env_key": None,
    },
    "nvidia_api": {
        "imports": "from langchain_nvidia_ai_endpoints import ChatNVIDIA   # NVIDIA NIM API ka client import karo",
        "llm_setup": 'llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # NVIDIA LLM object banao',
        "env_key": "NVIDIA_API_KEY",
    },
}

COMMON_HEADER = '''import os                                      # OS module for environment variables
from dotenv import load_dotenv                 # dotenv se .env file load karne ke liye
load_dotenv()                                  # .env file ko load karo
'''

def how_to_run(api_name, category, filename, expected=""):
    parts = [
        "# =============================================================",
        "# HOW TO RUN THIS FILE",
        "# =============================================================",
        "# Step 1: Make sure you are in the project root folder:",
        "#         cd langchain_by_ai",
        "# Step 2: Install all packages using UV:",
        "#         uv pip install -r requirements.txt",
        "# Step 3: Add your API key in the .env file:",
    ]
    cfg = API_CONFIGS[api_name]
    if cfg["env_key"]:
        parts.append(f"#         {cfg['env_key']}=your_key_here")
    else:
        parts.append("#         (Ollama runs locally - no API key needed)")
    parts.append(f"# Step 4: Run this file:")
    parts.append(f"#         uv run {api_name}/{category}/{filename}")
    if expected:
        parts.append(f"# Expected Output:")
        parts.append(f"#         {expected}")
    parts.append("# =============================================================")
    return "\n".join(parts)


def code(s):
    """Return content without outer triple quotes, stripping first newline."""
    if s.startswith("\n"):
        s = s[1:]
    return s


LECTURES = {
    "01_introduction": {
        "title": "Lecture 1: Introduction to LangChain",
        "code": code("""
# LangChain ek powerful framework hai jo LLM-based applications banane mein madad karta hai
# Is lecture mein hum LangChain ke basic concepts samjhenge
print("LangChain Learning Mentor - Introduction")  # Introduction print karo
print("=" * 50)                                    # Separator line print karo
print("LangChain ek open-source framework hai")     # Framework ka description
print("jo LLM-based applications banane mein use hota hai")  # Use case batayein
print("Yeh chain-of-thought, RAG, agents, etc. support karta hai")  # Features batayein
print("=" * 50)                                    # Separator line print karo
print("Key Features:")                             # Features ka heading
print("1. Prompt Templates - Dynamic prompts banayein")  # Feature 1
print("2. Chains - Multi-step pipelines banayein")       # Feature 2
print("3. Memory - Conversation history store karein")   # Feature 3
print("4. Agents - Autonomous decision making")          # Feature 4
print("5. RAG - Retrieval-Augmented Generation")         # Feature 5"""),
        "expected": "Framework introduction with key features list"
    },
    "02_prompt_template": {
        "title": "Lecture 2: PromptTemplate - Dynamic Prompt Building",
        "code": code("""
from langchain.prompts import PromptTemplate  # PromptTemplate class import karo

# Ek simple prompt template banao jismein variables ho
template = PromptTemplate(                     # PromptTemplate object banao
    input_variables=["topic"],                 # Variables define karo jo prompt mein use honge
    template="Explain {topic} simply."         # Actual prompt template jahan {topic} replace hoga
)
# Template ko format karke output dekho
output = template.format(topic="neural networks")  # topic variable ki value set karo
print("Formatted Prompt:")                     # Output heading print karo
print(output)                                  # Final prompt print karo

print("\\n--- Exercise: Multi-variable template ---")  # Exercise heading

# Do variables ke saath template banao
blog_template = PromptTemplate(                # Dusra PromptTemplate object banao
    input_variables=["topic", "tone"],         # Do variables define karo
    template='''Write a 3-sentence blog introduction about {topic}.
Use a {tone} tone.
'''
)
blog_prompt = blog_template.format(topic="AI ethics", tone="conversational")  # Dono variables set karo
print(blog_prompt)                             # Final formatted prompt print karo"""),
        "expected": "Two formatted prompts printed - first simple, second with tone"
    },
    "03_chat_prompt_template": {
        "title": "Lecture 3: ChatPromptTemplate - Multi-Role Messages",
        "code": code("""
from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate class import karo
from langchain.prompts import MessagesPlaceholder  # MessagesPlaceholder import karo

# Chat prompt template banao with system + human messages
chat_prompt = ChatPromptTemplate.from_messages([  # ChatPromptTemplate create karo
    ("system", "You are a helpful Python tutor."),  # System message - AI ka role define karo
    ("human", "{question}")                         # Human message - user ka question with variable
])

# Template ko format karo
messages = chat_prompt.format_messages(            # Messages array generate karo
    question="What is a decorator?"                # question variable ki value do
)
print("Generated Messages:")                       # Heading print karo
for msg in messages:                               # Har message loop karo
    print(f"Role: {msg.type}")                     # Message ka type (system/human) dikhao
    print(f"Content: {msg.content}")               # Message ka content dikhao
    print("-" * 40)                                # Separator print karo

print("\\n--- With MessagesPlaceholder ---")        # Advanced example heading

# MessagesPlaceholder ke saath template - memory ke liye
advanced_prompt = ChatPromptTemplate.from_messages([  # Advanced prompt banao
    ("system", "You are a helpful assistant."),       # System message
    MessagesPlaceholder(variable_name="history"),     # History placeholder for memory
    ("human", "{input}")                              # Current user input
])
print("Advanced prompt ready with MessagesPlaceholder")  # Confirmation print karo
print("Yeh memory ke saath chat applications mein use hota hai")  # Use case explain karo"""),
        "expected": "Two sets of chat messages printed - basic and with placeholder"
    },
    "04_chains_lcel": {
        "title": "Lecture 4: LLMChain & LCEL - Classic vs Modern Pipelines",
        "code": code("""
from langchain.prompts import PromptTemplate, ChatPromptTemplate  # Prompt classes import karo
from langchain.schema.output_parser import StrOutputParser  # Output parser import karo

# --- Classic LLMChain approach ---
print("=== Classic LLMChain Approach ===")         # Section heading print karo
template = PromptTemplate(                         # Prompt template banao
    input_variables=["topic"],                     # Input variable define karo
    template="Explain {topic} in one sentence."    # Template string
)
# Note: Classic LLMChain uses llm=llm parameter, example below:
# chain = LLMChain(llm=llm, prompt=template)
# result = chain.run(topic="RAG")
print("LLMChain creates: prompt + model combination")  # LLMChain ka concept explain karo
formatted = template.format(topic="RAG")              # Template ko manually format karo
print(f"Template output: {formatted}")                # Formatted template print karo

print("\\n=== Modern LCEL Approach ===")              # LCEL section heading

# LCEL chain banane ka tarika
prompt = ChatPromptTemplate.from_template(           # ChatPromptTemplate banao
    "Explain {topic} in one sentence."               # Template string
)
# LCEL chain: prompt | llm | parser
# Yeh pipe operator (|) se components ko jodta hai
print("LCEL chain structure: prompt | llm | parser")  # LCEL structure explain karo
print("LCEL streaming aur composition support karta hai")  # LCEL benefits
print("\\nLCEL is the modern preferred approach for new code")  # Recommendation

# StrOutputParser example
parser = StrOutputParser()                           # String output parser banao
print(f"StrOutputParser ready: {parser}")            # Parser confirmation"""),
        "expected": "Comparison of classic LLMChain vs modern LCEL approach"
    },
    "05_memory": {
        "title": "Lecture 5: Conversation Memory",
        "code": code("""
from langchain.memory import ConversationBufferMemory  # Buffer memory import karo
from langchain.memory import ConversationSummaryMemory  # Summary memory import karo
from langchain.memory import ConversationBufferWindowMemory  # Window memory import karo
from langchain.chains import ConversationChain  # ConversationChain import karo

# --- ConversationBufferMemory ---
print("=== ConversationBufferMemory ===")            # Section heading
buffer_memory = ConversationBufferMemory()           # Buffer memory object banao
buffer_memory.chat_memory.add_user_message("Hi, my name is Sara")  # User message add karo
buffer_memory.chat_memory.add_ai_message("Hello Sara! Nice to meet you")  # AI response add karo
print("Memory after 1 exchange:")                    # Status print karo
print(buffer_memory.chat_memory.messages)            # Saare messages print karo
print(f"Memory size: {len(buffer_memory.chat_memory.messages)} messages")  # Size dikhao

# ConversationChain with memory
print("\\nConversationChain ready with buffer_memory")  # Chain confirmation
# chain = ConversationChain(llm=llm, memory=buffer_memory)

# --- ConversationSummaryMemory ---
print("\\n=== ConversationSummaryMemory ===")          # Summary memory section
summary_memory = ConversationSummaryMemory(llm=llm) if 'llm' in dir() else None  # Summary memory banao
print("SummaryMemory compresses long conversations into summaries")  # Explain karo
print("Yeh token usage kam karta hai")                # Hindi mein benefit batayein

# --- ConversationBufferWindowMemory ---
print("\\n=== ConversationBufferWindowMemory ===")     # Window memory section
window_memory = ConversationBufferWindowMemory(k=2)   # Window memory with k=2
print("WindowMemory sirf last k turns store karta hai")  # Window concept explain karo
print("Yeh memory aur context ke beech balance banata hai")  # Benefit batayein"""),
        "expected": "Three memory types explained with examples"
    },
    "06_agents_tools": {
        "title": "Lecture 6: Tools & Agents - Runtime Decision Making",
        "code": code("""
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
print("\\n=== Agent Initialization ===")              # Agent section heading
print("Agent type: ZERO_SHOT_REACT_DESCRIPTION")     # Agent type batayein
print("Agent decision cycle: Thought -> Action -> Observation")  # ReAct pattern explain karo
print("\\nAgent ready with 2 tools: WordCounter, CharCounter")  # Summary

# Manual tool test
test_text = "The quick brown fox"                    # Test text
result = word_count(test_text)                       # Tool ko manually test karo
print(f"\\nManual test - WordCount('{test_text}'): {result}")  # Result print karo"""),
        "expected": "Custom tools created and agent initialization explained"
    },
    "07_rag": {
        "title": "Lecture 7: RAG Pipeline with VectorStores",
        "code": code("""
from langchain.schema import Document                     # Document class import karo
from langchain.text_splitter import RecursiveCharacterTextSplitter  # Text splitter import karo

# Sample documents banao
documents = [                                              # Documents ki list
    Document(                                              # Document 1
        page_content="LangChain supports LCEL for composable chains. LCEL ko prefer karo.",  # Content
        metadata={"source": "lecture1"}                     # Metadata
    ),
    Document(                                              # Document 2
        page_content="FAISS is a library for fast similarity search. Vector search ke liye use hota hai.",
        metadata={"source": "lecture2"}
    ),
    Document(                                              # Document 3
        page_content="Agents use tools to complete multi-step tasks. Agents autonomous hote hain.",
        metadata={"source": "lecture3"}
    ),
    Document(                                              # Document 4
        page_content="PromptTemplate dynamic prompts banane mein help karta hai.",
        metadata={"source": "lecture4"}
    ),
]

print("=== Sample Documents ===")                          # Heading
for doc in documents:                                      # Har document loop karo
    print(f"- {doc.page_content[:60]}...")                 # Content ka preview print karo
    print(f"  Source: {doc.metadata['source']}")           # Source print karo

# Text splitter (chunking ke liye)
text_splitter = RecursiveCharacterTextSplitter(            # Text splitter object
    chunk_size=100,                                        # Har chunk ka size (characters)
    chunk_overlap=20,                                      # Chunks ke beech overlap
    separators=["\\n\\n", "\\n", ".", " "]                     # Separators in priority order
)
print(f"Text splitter ready: chunk_size={text_splitter._chunk_size}, overlap={text_splitter._chunk_overlap}")  # Splitter details

# FAISS vector store setup (conceptual)
print("\\n=== RAG Pipeline Flow ===")                      # RAG flow heading
print("Step 1: Documents -> Text Splitter -> Chunks")      # Step 1
print("Step 2: Chunks -> Embeddings -> Vector Store")      # Step 2
print("Step 3: Query -> Retrieve similar chunks -> LLM -> Answer")  # Step 3
print("\\nRAG pipeline ready for Q&A over documents")       # Summary"""),
        "expected": "Sample documents, text splitter config, and RAG flow printed"
    },
}

EXERCISES = {
    "exercise_01": {
        "title": "Exercise 1: Build a reusable PromptTemplate",
        "code": code("""
from langchain.prompts import PromptTemplate  # PromptTemplate import karo
from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate import karo
from langchain.schema.output_parser import StrOutputParser  # Output parser import karo

# PromptTemplate example
pt = PromptTemplate(                               # PromptTemplate banao
    input_variables=["topic"],                     # Input variable
    template="Explain {topic} in simple terms."     # Template string
)
print("PromptTemplate ready!")                     # Confirmation print karo
formatted_pt = pt.format(topic="Machine Learning") # Template format karo
print(f"PT Output: {formatted_pt}")                # Output print karo

# ChatPromptTemplate example
cpt = ChatPromptTemplate.from_messages([           # ChatPromptTemplate banao
    ("system", "You are an expert teacher."),      # System role
    ("human", "Teach me about {topic}")            # Human message
])
print("ChatPromptTemplate ready!")                 # Confirmation
messages = cpt.format_messages(topic="Python")     # Messages format karo
for msg in messages:                               # Har message print karo
    print(f"  {msg.type}: {msg.content}")

# Key difference explain karo
print("Difference: PromptTemplate strings ke liye, ChatPromptTemplate multi-role ke liye")"""),
        "expected": "Formatted prompts from both template types"
    },
    "exercise_02": {
        "title": "Exercise 2: Use ChatPromptTemplate with system + human",
        "code": code("""
from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate import karo
from langchain.prompts import MessagesPlaceholder  # MessagesPlaceholder import karo

# Python tutor persona ke saath chat prompt banao
chat_prompt = ChatPromptTemplate.from_messages([   # ChatPromptTemplate create karo
    ("system", "You are a Python tutor who explains things using simple analogies."),  # System persona
    ("human", "{question}")                         # Human question placeholder
])

# Messages generate karo
messages = chat_prompt.format_messages(             # Messages array banao
    question="What is a decorator?"                 # User ka question
)
print("Generated Chat Messages:")                   # Heading print karo
for msg in messages:                                # Har message ke liye
    print(f"  Role: {msg.type}")                    # Role print karo
    print(f"  Content: {msg.content}")              # Content print karo
    print("-" * 30)                                 # Separator

# Advanced: MessagesPlaceholder ke saath
print("--- With MessagesPlaceholder (for memory) ---")  # Advanced section
advanced_prompt = ChatPromptTemplate.from_messages([      # Advanced prompt
    ("system", "You are a Python tutor."),               # System message
    MessagesPlaceholder(variable_name="history"),         # History placeholder
    ("human", "{question}")                              # Current question
])
print("Advanced prompt with MessagesPlaceholder created!")  # Confirmation
print("Yeh conversation history inject karne ke liye use hota hai")  # Hindi explanation"""),
        "expected": "Chat messages with system role and human question printed"
    },
    "exercise_03": {
        "title": "Exercise 3: Build an LCEL chain with output parsing",
        "code": code("""
from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate import karo
from langchain.schema.output_parser import StrOutputParser  # StrOutputParser import karo

# Prompt template banao
prompt = ChatPromptTemplate.from_template(          # ChatPromptTemplate from template
    "Summarize this in one sentence: {text}"        # Template with text variable
)

print("=== LCEL Chain Setup ===")                  # Heading
print("Chain components:")                         # Chain components heading
print("  1. prompt = ChatPromptTemplate")           # Component 1
print("  2. llm = ChatOpenAI (or other model)")     # Component 2
print("  3. parser = StrOutputParser")              # Component 3
print("")                                           # Blank line
print("Chain structure: prompt | llm | parser")     # LCEL pipe structure
print("")                                           # Blank line

# StrOutputParser example
parser = StrOutputParser()                          # Output parser banao
sample_text = "LangChain is a framework for building LLM applications."  # Sample text
print(f"Sample input text: {sample_text}")          # Input print karo
print(f"Parser ready: {type(parser).__name__}")     # Parser type print karo
print("LCEL chain invoke karega: prompt -> llm -> parser")  # Flow explain
print("Output: parsed string response from LLM")     # Expected output"""),
        "expected": "LCEL chain structure explained with parser setup"
    },
    "exercise_04": {
        "title": "Exercise 4: Create a SequentialChain",
        "code": code("""
from langchain.prompts import PromptTemplate  # PromptTemplate import karo

# Summarization prompt
summarize_prompt = PromptTemplate(                 # First chain ka prompt
    input_variables=["text"],                      # Input text variable
    template="Summarize the following: {text}"     # Summarize instruction
)
print("=== SequentialChain Setup ===")             # Section heading
print("Chain 1 - Summarization:")                  # First chain description
print(f"  Template: {summarize_prompt.template}")   # Template print karo

# Translation prompt
translate_prompt = PromptTemplate(                 # Second chain ka prompt
    input_variables=["text"],                      # Input text (will be summary)
    template="Translate the following to French: {text}"  # Translation instruction
)
print("Chain 2 - Translation:")                    # Second chain description
print(f"  Template: {translate_prompt.template}")   # Template print karo

# Chain flow demonstration
print("=== Chain Flow ===")                        # Flow heading
input_text = "LangChain is a framework for building LLM applications."  # Sample input
print(f"Input: {input_text}")                      # Input print karo
print("Step 1: Summarize the input text")          # Step 1
formatted_summary = summarize_prompt.format(text=input_text)  # Prompt format karo
print(f"  Prompt: {formatted_summary}")             # Formatted prompt print karo
print("Step 2: Translate the summary to French")   # Step 2
formatted_translate = translate_prompt.format(text="[summary from step 1]")  # Translation prompt
print(f"  Prompt: {formatted_translate}")           # Formatted prompt print karo
print("SimpleSequentialChain chains=[chain1, chain2]")  # Chain structure
print("Output of chain1 becomes input of chain2")   # Flow explanation"""),
        "expected": "Two chains defined with summarization -> translation flow"
    },
    "exercise_05": {
        "title": "Exercise 5: Add conversation memory to a chatbot",
        "code": code("""
from langchain.memory import ConversationBufferMemory  # Buffer memory import karo
from langchain.chains import ConversationChain  # ConversationChain import karo

print("=== Conversation Memory Exercise ===")     # Section heading

# Buffer memory create karo
memory = ConversationBufferMemory()                # Memory object banao
print("ConversationBufferMemory created!")         # Confirmation print karo

# Manual memory test (without API call)
print("Manual memory test:")                       # Test heading
memory.chat_memory.add_user_message("Hi, my name is Sara")  # User message add karo
memory.chat_memory.add_ai_message("Hello Sara! How can I help you today?")  # AI response add karo
memory.chat_memory.add_user_message("What is my name?")  # Second user message
memory.chat_memory.add_ai_message("Your name is Sara.")  # Second AI response

# Memory contents display karo
print(f"Total messages stored: {len(memory.chat_memory.messages)}")  # Message count
print("Conversation History:")                    # History heading
for i, msg in enumerate(memory.chat_memory.messages):  # Har message loop
    print(f"  [{i}] {msg.type}: {msg.content}")     # Message print karo

print("Memory inspection:")                       # Memory details
print(f"  buffer: {memory.buffer}")                # Buffer content print karo
print(f"  messages count: {len(memory.chat_memory.messages)}")  # Count

# ConversationChain setup (conceptual)
print("ConversationChain(llm=llm, memory=memory, verbose=True)")  # Chain setup
print("Chatbot memory system ready for multi-turn conversations!")   # Confirmation"""),
        "expected": "Memory test with conversation history printed"
    },
}

FUNCTIONS = {
    "01_prompt_template": {
        "title": "PromptTemplate",
        "code": code("""
from langchain.prompts import PromptTemplate  # PromptTemplate class import karo

# Basic PromptTemplate example
template = PromptTemplate(                         # PromptTemplate object banao
    input_variables=["topic"],                     # Variables define karo
    template="Explain {topic} simply."             # Template string
)
print("=== PromptTemplate ===")                    # Heading print karo
print(f"Template: {template.template}")            # Template print karo
print(f"Variables: {template.input_variables}")    # Variables print karo
formatted = template.format(topic="neural networks")  # Variable set karo
print(f"Formatted: {formatted}")                   # Output print karo

# Multiple variables example
multi_template = PromptTemplate(
    input_variables=["topic", "audience"],
    template="Explain {topic} to a {audience} audience."
)
formatted_multi = multi_template.format(
    topic="Python", audience="beginner"
)
print(f"Multi-variable: {formatted_multi}")"""),
        "expected": "Formatted prompt templates with single and multiple variables"
    },
    "02_chat_prompt_template": {
        "title": "ChatPromptTemplate",
        "code": code("""
from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate import karo

# Basic ChatPromptTemplate
chat_prompt = ChatPromptTemplate.from_messages([   # Messages se prompt banao
    ("system", "You are a helpful assistant."),    # System message
    ("human", "{question}")                         # Human message with variable
])
print("=== ChatPromptTemplate ===")                # Heading print karo
messages = chat_prompt.format_messages(             # Messages generate karo
    question="What is LangChain?"                  # Question set karo
)
for msg in messages:                                # Har message ke liye
    print(f"  [{msg.type}] {msg.content}")          # Role aur content print karo

# From_template shortcut
simple = ChatPromptTemplate.from_template(          # Simple template se banao
    "Tell me about {topic}"                        # Template string
)
print(f"From template: {simple}")"""),
        "expected": "Chat messages with system/human roles printed"
    },
    "03_messages_placeholder": {
        "title": "MessagesPlaceholder",
        "code": code("""
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

# MessagesPlaceholder ke saath prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])
print("=== MessagesPlaceholder ===")
print(f"Input variables: {prompt.input_variables}")
print("Placeholder 'history' messages ki list inject karega")

# Sample history
history = [
    HumanMessage(content="Hi, I'm Alice"),
    AIMessage(content="Hello Alice! How can I help?"),
]
print(f"Sample history: {len(history)} messages")"""),
        "expected": "MessagesPlaceholder structure with sample history"
    },
    "04_llm_chain": {
        "title": "LLMChain",
        "code": code("""
from langchain.prompts import PromptTemplate  # PromptTemplate import karo

# Prompt template banao
template = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in simple words."
)
print("=== LLMChain ===")
print(f"Template: {template.template}")
topic = "Machine Learning"
formatted = template.format(topic=topic)
print(f"Formatted Prompt: {formatted}")
print("LLMChain combines prompt + LLM:")
print("  chain = LLMChain(llm=llm, prompt=template)")
print("  result = chain.run(topic='ML')")
print("NOTE: LLMChain is the classic approach.")"""),
        "expected": "LLMChain structure explained with formatted prompt"
    },
    "05_simple_sequential_chain": {
        "title": "SimpleSequentialChain",
        "code": code("""
from langchain.prompts import PromptTemplate  # PromptTemplate import karo

# Chain 1: Summarization
summarize_prompt = PromptTemplate(
    input_variables=["text"],
    template="Summarize this: {text}"
)
print("=== SimpleSequentialChain ===")
print("Chain 1 (Summarize) template:")
print(f"  {summarize_prompt.template}")

# Chain 2: Translation
translate_prompt = PromptTemplate(
    input_variables=["text"],
    template="Translate to Hindi: {text}"
)
print("Chain 2 (Translate) template:")
print(f"  {translate_prompt.template}")

input_text = "LangChain is an amazing framework"
print(f"Input: {input_text}")
print("Flow: Chain1 output -> Chain2 input")
summarized = summarize_prompt.format(text=input_text)
print(f"After Chain1: {summarized}")
translated = translate_prompt.format(text="[summary from chain1]")
print(f"After Chain2: {translated}")"""),
        "expected": "Two chains connected sequentially with flow demonstration"
    },
    "06_sequential_chain": {
        "title": "SequentialChain",
        "code": code("""
from langchain.prompts import PromptTemplate  # PromptTemplate import karo

print("=== SequentialChain (Advanced) ===")
print("SimpleSequentialChain vs SequentialChain:")
print("  Simple: single input/output")
print("  Sequential: multiple named I/O variables")

chain1_prompt = PromptTemplate(
    input_variables=["input_text"],
    template="Summarize: {input_text}"
)
chain2_prompt = PromptTemplate(
    input_variables=["summary"],
    template="Translate this summary: {summary}"
)
print(f"Chain 1 input: input_text")
print(f"Chain 1 output: summary")
print(f"Chain 2 input: summary (from chain 1)")
print(f"Chain 2 output: translated_summary")
print("SequentialChain mein output_key aur input_variables map kar sakte hain")"""),
        "expected": "SequentialChain with named variables explained"
    },
    "07_lcel_pipe": {
        "title": "LCEL Pipe Operator",
        "code": code("""
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.output_parser import CommaSeparatedListOutputParser

print("=== LCEL Pipe Operator (|) ===")
print("Modern tarika hai chains banane ka")

# Example 1: StrOutputParser ke saath
prompt = ChatPromptTemplate.from_template(
    "Tell me a short story about {topic}"
)
parser = StrOutputParser()
print("Example 1 - StrOutputParser:")
print("  prompt | llm | parser")
print(f"  prompt: {prompt}")
print(f"  parser: {type(parser).__name__}")
print("  invoke({'topic': 'AI'}) -> string output")

# Example 2: CommaSeparatedListOutputParser
list_parser = CommaSeparatedListOutputParser()
print(f"Example 2 - List Parser:")
print(f"  parser: {type(list_parser).__name__}")
print("  Parses comma-separated output into list")

print("LCEL benefits: streaming, composable, type-safe")"""),
        "expected": "LCEL pipe operator explained with two parser examples"
    },
    "08_conversation_buffer_memory": {
        "title": "ConversationBufferMemory",
        "code": code("""
from langchain.memory import ConversationBufferMemory  # Buffer memory import karo

# Buffer memory create karo
memory = ConversationBufferMemory()                # Memory object
print("=== ConversationBufferMemory ===")

# Messages add karo
memory.chat_memory.add_user_message("Hi there!")
memory.chat_memory.add_ai_message("Hello! How can I assist?")
memory.chat_memory.add_user_message("What's the weather like?")
memory.chat_memory.add_ai_message("I don't have real-time weather data.")

# Display history
print("Conversation History:")
for i, msg in enumerate(memory.chat_memory.messages):
    print(f"  [{i}] {msg.type}: {msg.content}")

print(f"Total messages: {len(memory.chat_memory.messages)}")
print(f"Memory buffer: {memory.buffer}")
print("Yeh saari conversation history store karta hai")"""),
        "expected": "Full conversation history stored and printed"
    },
    "09_conversation_summary_memory": {
        "title": "ConversationSummaryMemory",
        "code": code("""
from langchain.memory import ConversationSummaryMemory  # Summary memory import karo

print("=== ConversationSummaryMemory ===")
print("Summary memory LLM ka use karke conversations ko compress karta hai")
print()
print("Benefits:")
print("  1. Kam token use hota hai")
print("  2. Lambi conversations mein bhi context preserve hota hai")
print("  3. Token limits exceed nahi hoti")

print("Example scenario:")
print("  50-turn conversation -> Summary Memory -> 1 paragraph summary")
print("  Buffer Memory -> 50 messages (high token cost)")
print("  Summary Memory -> 1 summary (low token cost)")

print("Best for: extended chat sessions with limited context windows")"""),
        "expected": "ConversationSummaryMemory benefits and use cases explained"
    },
    "10_conversation_window_memory": {
        "title": "ConversationBufferWindowMemory",
        "code": code("""
from langchain.memory import ConversationBufferWindowMemory

# Window memory with k=2 (sirf last 2 turns)
window_memory = ConversationBufferWindowMemory(k=2)
print("=== ConversationBufferWindowMemory ===")
print(f"Window size (k): {window_memory.k}")

messages = [
    ("user", "Hello"),
    ("ai", "Hi there!"),
    ("user", "How are you?"),
    ("ai", "I'm doing great!"),
    ("user", "What's Python?"),
    ("ai", "Python is a programming language."),
]

for role, content in messages:
    if role == "user":
        window_memory.chat_memory.add_user_message(content)
    else:
        window_memory.chat_memory.add_ai_message(content)

print(f"Total messages added: {len(messages)}")
print(f"Messages stored in memory: {len(window_memory.chat_memory.messages)}")
print("Window memory sirf last k turns store karta hai")
print("Yeh memory aur context ke beech balance banata hai")"""),
        "expected": "Window memory with k=2 showing sliding window behavior"
    },
    "11_initialize_agent": {
        "title": "initialize_agent",
        "code": code("""
from langchain.agents import initialize_agent, Tool, AgentType

def get_word_count(text: str) -> str:
    return f"Word count: {len(text.split())}"

tools = [
    Tool(
        name="WordCounter",
        func=get_word_count,
        description="Counts words in a text string."
    )
]

print("=== initialize_agent ===")
print("Agent Factory Function")
print(f"Tools configured: {len(tools)}")

print("Available Agent Types:")
print("  1. ZERO_SHOT_REACT_DESCRIPTION")
print("  2. CHAT_CONVERSATIONAL_REACT_DESCRIPTION")
print("  3. STRUCTURED_CHAT_ZERO_SHOT")
print("  4. OPENAI_FUNCTIONS")

print("Agent Pattern: initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION)")
print("Agent runtime par decide karta hai ki kaunsa tool use karna hai")"""),
        "expected": "Agent initialization explained with tool and agent types"
    },
    "12_tool": {
        "title": "Tool",
        "code": code("""
from langchain.agents import Tool  # Tool class import karo

def word_count(text: str) -> str:
    count = len(text.split())
    return f"The text has {count} words."

def char_count(text: str) -> str:
    return f"The text has {len(text)} characters."

tools = [
    Tool(
        name="WordCounter",
        func=word_count,
        description="Counts words in text. Input is a string."
    ),
    Tool(
        name="CharCounter",
        func=char_count,
        description="Counts characters in text. Input is a string."
    ),
]

print("=== LangChain Tool ===")
for t in tools:
    print(f"Tool: {t.name}")
    print(f"  Description: {t.description}")

test = "Hello world"
print(f"Test with input: '{test}'")
print(f"  {word_count(test)}")
print(f"  {char_count(test)}")

print("description field critical hai - LLM ise padhkar tool select karta hai")"""),
        "expected": "Multiple tools created and tested with sample input"
    },
    "13_agent_types": {
        "title": "AgentType",
        "code": code("""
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

print("Most common: ZERO_SHOT_REACT_DESCRIPTION")"""),
        "expected": "All agent types listed with descriptions"
    },
    "14_faiss_from_documents": {
        "title": "FAISS.from_documents",
        "code": code("""
from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter

print("=== FAISS.from_documents ===")

documents = [
    Document(page_content="LangChain supports LCEL for composable chains."),
    Document(page_content="FAISS is a library for fast similarity search."),
    Document(page_content="Agents use tools to complete multi-step tasks."),
    Document(page_content="Memory stores conversation history for context."),
]

print(f"Total documents: {len(documents)}")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20,
)
print(f"Text splitter ready: {text_splitter}")

print("FAISS.from_documents flow:")
print("Step 1: docs + embeddings -> FAISS index")
print("Step 2: index.similarity_search(query)")
print("FAISS vector store documents ko embed karke fast search provide karta hai")"""),
        "expected": "Document preparation and FAISS vector store flow explained"
    },
    "15_as_retriever": {
        "title": "as_retriever",
        "code": code("""
from langchain.schema import Document  # Document class import karo

print("=== as_retriever ===")

documents = [
    Document(page_content="LangChain supports LCEL for composable chains."),
    Document(page_content="FAISS is a library for fast similarity search."),
    Document(page_content="Agents use tools to complete multi-step tasks."),
    Document(page_content="Memory stores conversation history for context."),
]

print("Retriever ek vector store ko searchable banata hai")
print()
print("Configuration options:")
print("  search_kwargs={'k': 3}  -> top 3 results retrieve karega")
print("  search_type='similarity' -> similarity search")
print("  search_type='mmr'        -> maximum marginal relevance")

print("as_retriever() -> retriever object with .get_relevant_documents(query) method")"""),
        "expected": "Retriever configuration options explained"
    },
    "16_retrieval_qa": {
        "title": "RetrievalQA",
        "code": code("""
from langchain.chains import RetrievalQA  # RetrievalQA import karo

print("=== RetrievalQA ===")
print("RetrievalQA components:")
print("  1. LLM - Answer generation ke liye")
print("  2. Retriever - Relevant chunks dhundhne ke liye")
print("  3. Chain type - Processing strategy")

print("Chain Types:")
print("  - stuff       -> Saare documents ek saath LLM ko bheje")
print("  - map_reduce  -> Har document alag process, phir combine")
print("  - refine      -> Iterative refine karte jaaye")
print("  - map_rerank  -> Har document score karo, best select karo")

print("RetrievalQA.from_chain_type(llm=llm, retriever=retriever)")
print("qa_chain.run('What does FAISS do?')")
print("RAG pipelines ke liye RetrievalQA sabse common chain hai")"""),
        "expected": "RetrievalQA structure and chain types explained"
    },
    "17_str_output_parser": {
        "title": "StrOutputParser",
        "code": code("""
from langchain.schema.output_parser import StrOutputParser  # StrOutputParser import karo

print("=== StrOutputParser ===")
parser = StrOutputParser()
print(f"Parser type: {type(parser).__name__}")
print(f"Parser ready: {parser}")

print("Usage in LCEL:")
print("  chain = prompt | llm | parser")
print("  result = chain.invoke({'topic': 'AI'})")
print("  # result is a string")

print("Key features:")
print("  1. LLM AIMessage se content extract karta hai")
print("  2. LCEL mein common final step hai")
print("  3. Streaming support karta hai")

print("Sabse simple parser - sirf text extract karta hai")"""),
        "expected": "StrOutputParser features and LCEL usage explained"
    },
    "18_json_output_parser": {
        "title": "JsonOutputParser",
        "code": code("""
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.pydantic_v1 import BaseModel, Field

print("=== JsonOutputParser ===")

class Person(BaseModel):
    name: str = Field(description="full name")
    age: int = Field(description="age in years")
    city: str = Field(description="city of residence")

parser = JsonOutputParser(pydantic_object=Person)
print(f"Parser ready with schema: Person")
print(f"  Fields: name, age, city")

format_instructions = parser.get_format_instructions()
print(f"Format instructions:")
print(f"  {format_instructions[:150]}...")

print("Usage in LCEL:")
print("  prompt = ChatPromptTemplate(...)")
print("  chain = prompt | llm | parser")
print("  result = chain.invoke({'query': 'John is 28 and lives in Berlin'})")
print("  # result = {'name': 'John', 'age': 28, 'city': 'Berlin'}")"""),
        "expected": "JsonOutputParser with Pydantic schema explained"
    },
    "19_comma_separated_parser": {
        "title": "CommaSeparatedListOutputParser",
        "code": code("""
from langchain.output_parsers import CommaSeparatedListOutputParser

print("=== CommaSeparatedListOutputParser ===")
parser = CommaSeparatedListOutputParser()
print(f"Parser type: {type(parser).__name__}")

instructions = parser.get_format_instructions()
print(f"Format instructions: {instructions}")

sample_output = "apple, banana, orange, grape"
parsed = parser.parse(sample_output)
print(f"Sample input: '{sample_output}'")
print(f"Parsed output: {parsed}")
print(f"Type: {type(parsed)}")
print(f"List length: {len(parsed)} items")

print("Useful for: list generation, bullet points, item extraction")"""),
        "expected": "CommaSeparatedListOutputParser parsing example"
    },
    "20_recursive_text_splitter": {
        "title": "RecursiveCharacterTextSplitter",
        "code": code("""
from langchain.text_splitter import RecursiveCharacterTextSplitter

print("=== RecursiveCharacterTextSplitter ===")
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=40,
    length_function=len,
    separators=["\\n\\n", "\\n", ".", " ", ""]
)
print(f"Chunk size: {text_splitter._chunk_size}")
print(f"Chunk overlap: {text_splitter._chunk_overlap}")
print(f"Separators: {text_splitter._separators}")

sample_text = '''LangChain is a framework for developing LLM applications.
It provides tools for prompt management, chains, memory, agents, and RAG.
The framework supports multiple LLM providers like OpenAI, Groq, and Gemini.
LCEL (LangChain Expression Language) enables composable pipelines using the pipe operator.
'''

chunks = text_splitter.split_text(sample_text)
print(f"Sample text length: {len(sample_text)} chars")
print(f"Number of chunks: {len(chunks)}")
for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1} ({len(chunk)} chars):")
    print(f"  {chunk[:80]}...")"""),
        "expected": "Text splitter configuration and chunking demonstration"
    },
}


def generate_file(api_name, category, filename, content, expected=""):
    cfg = API_CONFIGS[api_name]
    header = f'"""\n{filename.replace(".py","").replace("_"," ").title()} — {api_name.replace("_api","").upper()} API\n"""'
    api_setup = f'''
# --- {cfg["env_key"] or "OLLAMA"} Setup ----------
{cfg["imports"]}
{cfg["llm_setup"]}
'''
    text = header + "\n" + COMMON_HEADER + api_setup + "\n" + content
    text += "\n\n\n" + how_to_run(api_name, category, filename, expected)
    path = os.path.join(BASE, api_name, category, filename)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    total = 0
    # Lectures (7 per API x 4 = 28)
    for api_name in API_CONFIGS:
        for code_name, lecture in sorted(LECTURES.items()):
            filename = f"{code_name}.py"
            generate_file(api_name, "lectures", filename, lecture["code"], lecture["expected"])
            total += 1
    # Exercises (5 per API x 4 = 20)
    for api_name in API_CONFIGS:
        for code_name, exercise in sorted(EXERCISES.items()):
            filename = f"{code_name}.py"
            generate_file(api_name, "exercises", filename, exercise["code"], exercise["expected"])
            total += 1
    # Functions (20 per API x 4 = 80)
    for api_name in API_CONFIGS:
        for code_name, func in sorted(FUNCTIONS.items()):
            filename = f"{code_name}.py"
            generate_file(api_name, "functions", filename, func["code"], func["expected"])
            total += 1
    print(f"Generated {total} .py files across 4 APIs")


if __name__ == "__main__":
    main()
