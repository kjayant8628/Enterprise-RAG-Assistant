Note: This repository is a portfolio adaptation of work completed during my HCL Technologies internship. It excludes proprietary assets and has been reorganized for public demonstration purposes.


# 🏢 Enterprise RAG Assistant

A production-ready **AI-powered Document Assistant** built with **FastAPI**, combining **JWT Authentication**, **Role-Based Access Control (RBAC)**, and a **Retrieval-Augmented Generation (RAG)** pipeline for secure document-based question answering.

This project was developed during my **HCL Technologies AI & Backend Development Internship** to explore secure backend development and enterprise-grade AI applications.

---

# 🚀 Project Overview

This application combines modern backend engineering with AI-powered information retrieval.

The system authenticates users using **JWT tokens**, protects APIs through **Role-Based Access Control (RBAC)**, processes uploaded documents into semantic embeddings, stores them inside a **ChromaDB Vector Database**, and retrieves relevant context to generate intelligent responses.

The project demonstrates the complete lifecycle of a secure AI application, from user authentication to document ingestion and LLM-powered question answering.

---

# ✨ Features

## 🔐 Authentication & Security

- JWT Authentication
- Role-Based Access Control (RBAC)
- Secure User Registration
- User Login
- Protected API Endpoints
- Password Hashing using bcrypt
- Email Verification Workflow
- Rate Limiting against brute-force attacks
- CORS Configuration

---

## 🤖 AI Backend

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- ChromaDB Vector Database
- Document Chunking
- Embedding Generation
- Context Retrieval
- LLM Response Generation

---

## 🌐 Frontend

- Responsive Login Interface
- User Registration
- Protected Profile Access
- Chat Interface
- JavaScript API Integration

---

# 🧠 System Architecture

```text
                    User

                     │

                     ▼

          HTML / CSS / JavaScript

                     │

                     ▼

        FastAPI Authentication API

             JWT + RBAC Security

                     │

                     ▼

         Protected Backend Services

                     │

        ┌────────────┴────────────┐

        ▼                         ▼

Document Processing         User Requests

        │                         │

        ▼                         ▼

Sentence Embeddings     Semantic Retrieval

        │                         │

        └────────────┬────────────┘

                     ▼

             ChromaDB Vector Store

                     │

                     ▼

               LLM Response

                     │

                     ▼

                Frontend UI
```

---

# 📂 Repository Structure

```text
Enterprise-RAG-Assistant
│
├── authentication/
│   ├── main.py
│   ├── database_setup.py
│   └── static/
│
├── backend/
│   ├── app.py
│   ├── chatbot.py
│   ├── config.py
│   ├── document_loader.py
│   ├── embedder.py
│   ├── ingest.py
│   ├── pull_model.py
│   ├── text_splitter.py
│   ├── vector_store.py
│   ├── chroma_db/
│   └── data/
│
├── frontend/
│
├── screenshots/
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# ⚙️ Tech Stack

## Backend

- FastAPI
- Python
- SQLite

## Security

- JWT Authentication
- Role-Based Access Control
- bcrypt
- python-jose
- slowapi

## AI & Retrieval

- ChromaDB
- Sentence Transformers
- LangChain
- Embeddings
- Semantic Search

## Frontend

- HTML
- CSS
- JavaScript

---

# 🔄 Application Workflow

```text
User Registration

        │

        ▼

Email Verification

        │

        ▼

User Login

        │

        ▼

JWT Token Issued

        │

        ▼

Access Protected APIs

        │

        ▼

Upload Documents

        │

        ▼

Document Chunking

        │

        ▼

Embedding Generation

        │

        ▼

Vector Database Storage

        │

        ▼

User Question

        │

        ▼

Semantic Retrieval

        │

        ▼

LLM Answer Generation

        │

        ▼

Response Returned
```

---

# 📸 Screenshots

## Authentication

*(Insert login page screenshot)*

## User Registration

*(Insert registration screenshot)*

## AI Chat Interface

*(Insert chatbot screenshot)*

## FastAPI Swagger

*(Insert `/docs` screenshot)*

---

# ▶️ Installation

Clone the repository

```bash
git clone https://github.com/kjayant8628/Enterprise-RAG-Assistant.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Authentication Service

```bash
uvicorn authentication.main:app --reload
```

Run AI Backend

```bash
python backend/app.py
```

---

# 🔒 Security Features

- JWT Authentication
- Secure Password Hashing
- Email Verification
- Rate Limiting
- Protected API Endpoints
- Role-Based Access Control

---

# 📈 Future Improvements

- Multi-user document spaces
- Role-based document permissions
- Streaming responses
- Docker deployment
- Kubernetes support
- Redis caching
- PostgreSQL integration
- LangGraph workflow orchestration

---

# 🎯 Learning Outcomes

This project demonstrates practical experience with:

- FastAPI Development
- REST API Design
- JWT Authentication
- RBAC Authorization
- Backend Security
- Retrieval-Augmented Generation
- Vector Databases
- Semantic Search
- AI Backend Development
- Frontend Integration

---

# 👨‍💻 Author

**Jayant Kumar**

AI Engineer | Machine Learning Engineer | Backend Developer

Building secure AI applications that combine modern backend engineering with intelligent retrieval systems.
