
# 📘 Document Q&A API (FastAPI + Groq LLM)

This project is a **FastAPI-powered Q&A service** that answers questions based on the content of a local text document.  
It uses **Groq LLM (Llama3-8B)** for fast and accurate responses, and loads both context and prompt templates dynamically.

## 📁 Project Structure
```
app/
│── main.py
│── config.py
│── doc_qa.py
│
├── data/
│   └── info.txt
│
└── prompts/
    └── qa_prompt.txt

.env
requirements.txt
README.md
```

## 🚀 Features
- Answers questions based on **local document content**
- Uses **Groq LLM (Llama3-8B-8192)** for chat completions
- Clean and modular code structure
- FastAPI endpoint for easy integration
- Secure environment variable loading using `.env`
- Custom Q&A prompt template system

## 🛠️ Installation
### 1️⃣ Clone the repository
```bash
git clone <your-repository-url>
cd app
```

### 2️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

## 🔐 Environment Variables
Create a file named `.env` in the project root and add:
```
GROQ_API_KEY=your_groq_api_key_here
```

## ▶️ Run the API
Start the FastAPI server using Uvicorn:
```bash
uvicorn app.main:app --reload
```

API:
```
http://127.0.0.1:8000
```

Swagger UI:
```
http://127.0.0.1:8000/docs
```

## 📡 API Endpoint
### POST /doc-qa
**Request:**
```json
{
  "question": "What is the document about?"
}
```

**Response:**
```json
{
  "answer": "Generated answer from Llama3 model..."
}
```

## 🧠 How It Works
1. Loads Groq API client (`config.py`)
2. Reads context from `data/info.txt`
3. Loads template from `prompts/qa_prompt.txt`
4. Formats final prompt
5. Sends to Groq LLM (`llama3-8b-8192`)
6. Returns answer as JSON

## 📦 Dependencies
```
fastapi
groq
python-dotenv
pydantic
```

## 📄 Prompt Template (qa_prompt.txt)
```
You are an AI assistant. Use only the context below to answer the question.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
```

## 🔒 Security
- `.env` must never be uploaded
- Add `.env.example` for reference

## 🏁 Future Improvements
- Streaming responses
- Multi-file KB
- Authentication
- Web UI
