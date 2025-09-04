# 🛍️ Conversational Shopping Assistant (Agentic AI)

An **agentic AI-powered e-commerce assistant** built with **FastAPI + LangChain + FAISS + MySQL**.  
The assistant enables **conversational product search** using semantic similarity search on product data.  

---

## ✨ Features
- 💬 Conversational shopping assistant powered by LLMs.
- 🔍 Semantic product search with **FAISS vector index**.
- 🗄️ Products loaded from **MySQL database**.
- ⚡ REST API built using **FastAPI**.
- 🧠 Uses **LangChain agents** to orchestrate tools.
- 📦 Modular project structure (services, tools, routes).
- 🔒 Environment variable configuration with `.env`. 

---
```bash
conversational_product_search/
│── app/
│ ├── main.py # FastAPI entrypoint
│ ├── config.py # Config/env settings
│ ├── api/
│ │ └── chat_routes.py # API routes for assistant
│ ├── services/
│ │ ├── chat_service.py # Business logic (LLM agent)
│ │ └── index_service.py # FAISS index builder + search
│ └── tools/
│ └── catalog_search_tool.py # Search tool for LangChain agent
│
│── faiss_index/ # Stored FAISS index (generated)
│── requirements.txt # Python dependencies
│── .env # Environment variables
│── .gitignore # Ignored files (venv, cache, DS_Store, etc.)
│── README.md # Project documentation

```
---

## ⚙️ Setup Instructions

### 1. Clone repo
```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```
### 2. Install dependencies
```bash
pip install -r requirements.txt
```
### 3. Configure environment
```
OPENAI_API_KEY=your_openai_api_key_here

# DB Credentials
DB_HOST=<DB_HOST>
DB_USER=<DB_USERNAME>
DB_PASSWORD=<DB_PASSWORD>
DB_NAME=<DB_NAME>
DB_PORT=<DB_PORT>
```
### 4. Run the server
```
uvicorn app:app --reload --port 8000
```
