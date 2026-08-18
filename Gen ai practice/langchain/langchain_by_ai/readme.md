# LangChain Learning Mentor

A comprehensive, multi-API LangChain learning project designed to teach LLM application development from fundamentals to production-ready agents. Contains 128 runnable Python files across 4 API providers covering 7 lectures, 5 exercises, and 20 functions.

## Folder Structure

```
langchain_by_ai/
├── grok_api/              # Groq API (llama3-8b-8192)
│   ├── lectures/          # 7 lecture files
│   ├── exercises/         # 5 exercise files
│   └── functions/         # 20 function reference files
├── gemini_api/            # Google Gemini (gemini-pro)
│   ├── lectures/
│   ├── exercises/
│   └── functions/
├── ollama_api/            # Local Ollama (llama3)
│   ├── lectures/
│   ├── exercises/
│   └── functions/
├── nvidia_api/            # NVIDIA NIM (llama3-70b-instruct)
│   ├── lectures/
│   ├── exercises/
│   └── functions/
├── requirements.txt
├── .env
└── readme.md
```

## Setup Instructions

### Prerequisites
- Python 3.10+
- [UV](https://docs.astral.sh/uv/) package manager
- API keys (Groq, Google, NVIDIA) or Ollama installed locally

### Step 1: Install UV
```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Step 2: Create Virtual Environment & Install Dependencies
```bash
cd langchain_by_ai
uv venv
uv pip install -r requirements.txt
```

### Step 3: Add API Keys
Edit the `.env` file in the project root:
```
GROK_API_KEY=gsk_your_groq_key
GEMINI_API_KEY=your_gemini_key
NVIDIA_API_KEY=your_nvidia_key
# Ollama runs locally — no API key needed
```

### Step 4: Run Any File
```bash
uv run grok_api/lectures/02_prompt_template.py
uv run gemini_api/exercises/exercise_03.py
uv run ollama_api/functions/12_tool.py
uv run nvidia_api/functions/15_as_retriever.py
```

## What's Covered

### 7 Lectures
| # | Topic | Key Concepts |
|---|-------|-------------|
| 1 | Introduction to LangChain | Framework overview, features |
| 2 | PromptTemplate | Dynamic prompts, variables |
| 3 | ChatPromptTemplate | Multi-role messages, MessagesPlaceholder |
| 4 | LLMChain & LCEL | Classic vs modern pipelines |
| 5 | Conversation Memory | Buffer, Summary, Window memory |
| 6 | Tools & Agents | Custom tools, ReAct pattern |
| 7 | RAG Pipeline | Document loading, text splitting, vector stores |

### 5 Exercises
| # | Topic | Difficulty |
|---|-------|-----------|
| 1 | Build a reusable PromptTemplate | Easy |
| 2 | ChatPromptTemplate with persona | Easy |
| 3 | LCEL chain with output parsing | Easy |
| 4 | SequentialChain pipeline | Medium |
| 5 | Conversation memory chatbot | Medium |

### 20 Functions
PromptTemplate, ChatPromptTemplate, MessagesPlaceholder, LLMChain, SimpleSequentialChain, SequentialChain, LCEL Pipe, ConversationBufferMemory, ConversationSummaryMemory, ConversationBufferWindowMemory, initialize_agent, Tool, AgentType, FAISS.from_documents, as_retriever, RetrievalQA, StrOutputParser, JsonOutputParser, CommaSeparatedListOutputParser, RecursiveCharacterTextSplitter

## API Providers

| Folder | Provider | Model |
|--------|----------|-------|
| `grok_api/` | Groq | `llama3-8b-8192` |
| `gemini_api/` | Google Gemini | `gemini-pro` |
| `ollama_api/` | Ollama (local) | `llama3` |
| `nvidia_api/` | NVIDIA NIM | `meta/llama3-70b-instruct` |

## File Structure Conventions

Every `.py` file follows a strict pattern:
- Docstring header explaining the file
- `.env` loading via `python-dotenv`
- API-specific LLM setup
- Run-ready code with inline line-by-line comments
- `HOW TO RUN` section at the bottom with step-by-step instructions

## Key LangChain Primitives

- **PromptTemplate**: Dynamic string prompts with `{variable}` placeholders
- **ChatPromptTemplate**: Multi-role message sequences
- **LCEL (`|`)**: Modern pipe-based chain composition
- **Memory**: Conversation history management (buffer, summary, window)
- **Agents**: Autonomous Runtime Decision Making with ReAct pattern
- **RAG**: Retrieval-Augmented Generation with vector stores
- **Output Parsers**: Structured output extraction (string, JSON, list)

## Learning Path

1. Start with PromptTemplate and ChatPromptTemplate
2. Move to chain construction (LLMChain, LCEL)
3. Add memory for conversation context
4. Build tools and agents for autonomous behavior
5. Implement RAG pipelines for document Q&A
6. Master structured output with parsers
7. Combine everything into production-ready applications
