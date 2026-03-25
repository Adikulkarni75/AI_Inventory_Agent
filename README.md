# 📦 AI Agentic Inventory Management System

## 🚀 Overview

This project is an end-to-end AI-powered inventory management system that enables users to interact with a warehouse database using natural language.

It leverages a modern **agentic AI architecture**, combining a Large Language Model (LLM), tool-calling, and a vector database to deliver intelligent, context-aware responses.

The system is designed to simulate a production-grade AI workflow with modular components, reliable execution, and containerized deployment.

---

## ✨ Key Features

- 🧠 Natural Language Interface for inventory queries  
- 🔧 Agent-based Tool Calling for structured actions  
- 📊 Inventory Analysis (stock levels, low stock detection)  
- 🔍 Semantic Search using Vector Database (FAISS)  
- 🤖 AI-powered Product Recommendations  
- 💻 Interactive UI built with Streamlit  
- 🐳 Fully Dockerized for reproducibility and deployment  

---

## 🏗️ System Architecture

User Input (Streamlit UI)
↓
AI Agent (LLM)
↓
Decision Layer (Tool Calling)
↓
┌───────────────┬────────────────┐
│ Inventory DB │ Vector DB │
│ (Structured) │ (Semantic) │
└───────────────┴────────────────┘
↓
Response

---

## ⚙️ Tech Stack

- **Language:** Python  
- **Frontend/UI:** Streamlit  
- **LLM Provider:** Groq (Llama-based models)  
- **Vector Database:** FAISS  
- **Embeddings:** Sentence Transformers  
- **Containerization:** Docker, Docker Compose  

---

## 🧠 Agent Capabilities

The AI agent is capable of:

- Understanding natural language queries  
- Translating user intent into structured actions  
- Executing tool-based operations such as:
  - Checking product stock  
  - Listing all inventory items  
  - Identifying low-stock products  
  - Recommending similar products  
- Combining structured database lookup with semantic retrieval  

---

## 🔍 Vector Database (RAG Implementation)

- Product data is embedded using Sentence Transformers  
- FAISS is used for efficient similarity search  
- Enables semantic queries such as:
  - “Suggest a laptop”
  - “Find similar items”

This enhances the agent’s ability to understand **meaning, not just keywords**.

---

## 🗄️ Inventory System Design

- Lightweight in-memory inventory system  
- Abstracted through tool functions  
- Ensures:
  - Deterministic execution  
  - Safety (no arbitrary query execution)  
  - Clear separation of concerns  

---

## ⚡ Fine-Tuning Approach

Due to the 48-hour constraint, full LoRA/QLoRA fine-tuning was not implemented.

Instead, the system simulates fine-tuned behavior using:

- Structured prompting  
- Controlled tool-calling schemas  
- Domain-specific instruction design  

### Planned Improvements:

- LoRA fine-tuning for text-to-SQL and tool selection  
- Custom datasets for improved reasoning  
- Enhanced multi-step agent workflows  

---

## 🎯 Design Decisions

- **Tool abstraction over raw SQL**  
  → Improves reliability and prevents unsafe queries  

- **FAISS for vector search**  
  → Fast and lightweight for semantic retrieval  

- **Groq LLM for inference**  
  → Low latency and efficient performance  

- **Modular architecture**  
  → Easy to scale and maintain  

---

## ⚠️ Limitations

- No direct SQL/NoSQL query generation  
- Fine-tuning not implemented (simulated via prompting)  
- Limited multi-step reasoning capability  

---

## 🔮 Future Enhancements

- Real database integration (PostgreSQL / MongoDB)  
- LoRA-based fine-tuning for domain adaptation  
- Multi-agent orchestration  
- Advanced analytics & reporting  

---

## 🐳 Docker Setup

### Run the application:

```bash
docker-compose up --build