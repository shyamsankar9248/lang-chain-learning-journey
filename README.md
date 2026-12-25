# LangChain & LLM Engineering Practice

A hands-on learning repository focused on exploring LangChain, Large Language Models (LLMs), AI agents, and modern AI application development using Python.

This repository documents my practical learning, coding experiments, and implementation of key concepts in the LLM ecosystem.

## Technologies & Tools

- **Programming Language:** Python
- **LLM Framework:** LangChain
- **Agent Framework:** LangGraph
- **AI Models:** Groq, Google Gemini
- **Protocol:** Model Context Protocol (MCP)
- **Concepts:** Prompt Engineering, Tool Calling, RAG, Agent Memory
- **Environment Management:** Python Virtual Environments, dotenv
- **Version Control:** Git & GitHub

## Topics Covered

### 1. LangChain Fundamentals
- Chat Models
- Messages
- Prompt Templates
- Structured Output
- Model Invocation
- Streaming Responses

### 2. Tools & AI Agents
- Custom Tool Creation
- Tool Calling
- Agent Creation
- Agent Execution
- Agent Middleware

### 3. Asynchronous Programming
- Async and Await.
- Coroutines
- Asyncio
- Asynchronous Agent Execution

### 4. Model Context Protocol (MCP)
- MCP Fundamentals
- MCP Client and Server
- Tool Integration
- Connecting MCP Servers with AI Agents

### 5. Retrieval-Augmented Generation (RAG)
- Document Loading
- Text Splitting
- Embeddings
- Vector Stores
- Retrieval
- RAG Pipelines

### 6. LangGraph
- Graph-Based Workflows
- State Management
- Checkpointing
- Conversation Memory

## Repository Structure

```text
llm-engineering-practice/
│
├── langchain_basics/
├── prompts/
├── tools/
├── agents/
├── asynchronous_programming/
├── mcp/
├── rag/
├── langgraph/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

*The repository structure will evolve as new concepts and exercises are added.*

## Setup & Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/llm-engineering-practice.git
```

**2. Navigate to the project directory**

```bash
cd llm-engineering-practice
```

**3. Create a virtual environment**

```bash
python -m venv lang_env
```

**4. Activate the virtual environment (Windows)**

```bash
lang_env\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Configure environment variables**

Create a `.env` file and add the API keys required by your applications.

```env
GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_google_api_key
```

Never commit API keys or sensitive credentials to GitHub.

## Learning Objectives

- Understand the fundamentals of LLM application development.
- Practise building LLM-powered applications using LangChain.
- Explore AI agents and external tool integration.
- Understand MCP and its role in connecting AI applications with external systems.
- Implement basic RAG workflows.
- Explore stateful and graph-based agent architectures.

## Progress

This repository is continuously updated with new exercises, implementations, and experiments as I explore the LLM engineering ecosystem.

## Author

**Shyam Sankar**

MCA Graduate | Python & Web Development | Exploring LLM Engineering

---

*Learning by building, experimenting, and improving....*
