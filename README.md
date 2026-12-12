# 🤖 AI PDF Chatbot

An AI-powered PDF Chatbot that allows users to upload PDF documents and ask questions based on their content.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generate context-based answers using Google's Gemini API.

## 🚀 Features

- Upload PDF documents.
- Extract text from PDF files.
- Split extracted text into smaller chunks.
- Generate embeddings for semantic search.
- Retrieve relevant information using FAISS.
- Ask questions about uploaded PDF documents.
- Generate answers using Google Gemini API.
- Reject questions that are not related to the uploaded PDF.
- Simple and user-friendly React interface.

## 🛠️ Tech Stack

**Frontend**
- React.js
- JavaScript
- CSS

**Backend**
- Python
- FastAPI
- Uvicorn

**AI & RAG**
- Google Gemini API
- Sentence Transformers
- FAISS
- PyMuPDF

## 📂 Project Structure

```text
AI-PDF-CHATBOT/
│
├── backend/
│   ├── main.py
│   ├── text_chunker.py
│   ├── requirements.txt
│   └── ...
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── ...
│
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ShubhamGupta369/AI-PDF-Chatbot.git
```

### 2. Backend Setup

```bash
cd AI-PDF-Chatbot/backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the backend folder:

```env
GEMINI_API_KEY=your_api_key_here
```

Start the backend server:

```bash
uvicorn main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### 3. Frontend Setup

Open another terminal:

```bash
cd AI-PDF-Chatbot/frontend
```

Install dependencies:

```bash
npm install
```

Start the frontend:

```bash
npm run dev
```

Open the local URL displayed in your terminal.

## 🔄 How It Works

1. User uploads a PDF document.
2. Backend extracts text using PyMuPDF.
3. Extracted text is divided into smaller chunks.
4. Sentence Transformers generates embeddings.
5. FAISS retrieves relevant chunks based on the user's question.
6. Gemini API generates an answer using the retrieved PDF context.
7. The chatbot responds with information from the uploaded document.

## 🎯 Project Objective

The main objective of this project is to build a document-based AI assistant that helps users find information from PDF files quickly without manually reading the entire document.

## 👨‍💻 Author

**Shubham Gupta**

GitHub: https://github.com/ShubhamGupta369


## 📸 Project Screenshots

### Screenshot 1
![Screenshot 1](Screenshot%202026-12-12%20163516.png)

### Screenshot 2
![Screenshot 2](Screenshot%202026-12-12%20163617.png)

### Screenshot 3
![Screenshot 3](Screenshot%202026-12-12%20163845.png)

### Screenshot 4
![Screenshot 4](Screenshot%202026-12-12%20163941.png)

### Screenshot 5
![Screenshot 5](Screenshot%202026-12-12%20165033.png)
