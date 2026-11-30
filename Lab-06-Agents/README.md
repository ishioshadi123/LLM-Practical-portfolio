# Lab sheet 06 - Building a Tool-Using AI Agent with Ollama

- Four different tasks are completed in seperate python files
  - Part A - A1_calculator_agent.py and A2_multi_tool.py
  - Part B - B_memory_agent.py
  - Part C - C_rag_agent.py
  - Part D - D_agent_google_api.py

- Objective - To build AI agents from scratch using LLM with Ollama and LangChain

## Part A – Building a Calculator Agent

### A1_calculator_agent.py

- Create AI agent capable of calculater operations
- Use Llama 3.2 running locally via Ollama and automatically launches Windows calculator to perform operations.

Implementation process:

- Initialize LLM
- Define calculator tool
- Register tool
- Build agent
- Run agnet

## Results:

### Addition:

![alt text](screenshots/A1_calculator/add.png)

### Substraction:

![alt text](screenshots/A1_calculator/substract.png)

### Multiplication:

![alt text](screenshots/A1_calculator/multiply.png)

### Division:

![alt text](screenshots/A1_calculator/divide.png)

## Part A- Connecting multiple tools to calculator

### A2_multi_tool.py

- Included tools and results:
  - calculator - calculator
    ![alt text](screenshots/A2_multi/cal.png)

  - date and time - get_datetime()
    ![alt text](screenshots/A2_multi/date.png)

  - notepad - open_notepad()
    ![alt text](screenshots/A2_multi/notepad.png)

  - file search - search_file()
    ![alt text](screenshots/A2_multi/search.png)

  - file create - create_file()
    ![alt text](screenshots/A2_multi/create.png)

  - system information - system_info()
    ![alt text](screenshots/A2_multi/spec.png)

## Part B - Give your AI Agent Memory

### B-memory_agent.py

- Build memeory using SQLite so agent can remeber information

- Tasks involved:
  - create SQLIte database (agent_memo.db)
  - save memory and retrieve memory functions
  - register tool

### Results:

![alt text](screenshots/B_memo/image.png)

## Part C - RAG powered AI Agent

### C_rag_agent.py (combined with lab 05)

- Build AI agent that cab retrieve information from external knowledge base
- This agent is combined with the university RAG of lab 05

- Implemntation:

```text
User Query
      ↓
Vector Search
      ↓
Relevant Document
      ↓
Retrieved Context
      ↓
LLM Response
```

- Components:
  - Embedding model - OllamaEmbeddings()
  - Vector store
  - RAG search tool is defined
  - Registered tools

### Results:

![alt text](screenshots/C_rag/image.png)

## Part D - Build with more tools

### D_agent_google_api.py

- AI agent interacting with Google calendar

- Google cloud project was created and enabled
- created credentials - credentials.json
- configure authentication - token.json
- calendar tool and schedule tool created
- register tools

### Results:

- Adding a new event to the calendar
  ![alt text](screenshots/D_google/create.png)
- Checking today's schedule
  ![alt text](screenshots/D_google/image1.png)

# Observations

- Tool integration improved agent's capabilities
- SQLite enabled memory storage
- RAG allowed retieval of information from knowlde base

# Learning outcome

- To build and deploy simple AI agents from scratch
- Implementing memory storage for agents
- Integrating external tools via APIs
- Good understanding of agent orchestration
