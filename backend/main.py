
import pymupdf
import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
from pydantic import BaseModel

from text_chunker import split_text
from embedding import generate_embeddings, model
from vector_store import create_vector_store, search_vectors


app = FastAPI(
    title="AI PDF Chatbot",
    description="Ask questions from your uploaded PDF",
    version="1.0.0"
)
# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Store uploaded PDF data in memory
pdf_store = {}


# Question Request Model
class QuestionRequest(BaseModel):
    filename: str
    question: str


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to AI PDF Chatbot!",
        "status": "Backend is running successfully"
    }


# PDF Upload API
@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    # Step 1: Check PDF file extension
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    # Step 2: Read uploaded PDF
    file_content = await file.read()

    # Step 3: Extract text from PDF
    try:
        pdf_document = pymupdf.open(
            stream=file_content,
            filetype="pdf"
        )

        extracted_text = ""

        for page in pdf_document:
            extracted_text += page.get_text() + "\n"

        total_pages = len(pdf_document)

        pdf_document.close()

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted PDF file"
        )

    # Step 4: Check extracted text
    if not extracted_text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found in PDF"
        )

    # Step 5: Split text into chunks
    chunks = split_text(extracted_text)

    # Step 6: Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Step 7: Create FAISS vector database
    index = create_vector_store(embeddings)

    # Step 8: Save PDF data in memory
    pdf_store[file.filename] = {
        "chunks": chunks,
        "index": index
    }

    # Step 9: Return response
    return {
        "message": "PDF uploaded and indexed successfully!",
        "filename": file.filename,
        "total_pages": total_pages,
        "total_characters": len(extracted_text),
        "total_chunks": len(chunks),
        "total_vectors": index.ntotal
    }



# Ask Question API
@app.post("/ask-question")
def ask_question(request: QuestionRequest):

    # Step 1: Check whether PDF exists
    if request.filename not in pdf_store:
        raise HTTPException(
            status_code=404,
            detail="PDF not found. Please upload PDF first."
        )

    # Step 2: Get uploaded PDF data
    pdf_data = pdf_store[request.filename]

    chunks = pdf_data["chunks"]
    index = pdf_data["index"]

    # Step 3: Check question
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    # Step 4: Generate question embedding
    query_embedding = model.encode(
        request.question,
        convert_to_numpy=True
    )

    # Step 5: Search relevant chunks
    results = search_vectors(
        index,
        query_embedding,
        chunks,
        top_k=3
    )

    # Step 6: Prepare PDF context
    context = "\n\n".join(results)

    # Step 7: Create prompt for Gemini
    prompt = f"""
    You are an AI PDF assistant.

    Answer the user's question ONLY using the provided PDF context.

    Rules:
    1. Do not use outside knowledge.
    2. If the answer is not available in the context,
       say: "This information is not available in the uploaded PDF."
    3. Give clear and simple answers.

    PDF Context:
    {context}

    User Question:
    {request.question}
    """

    # Step 8: Generate answer using Gemini
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        answer = response.text

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Gemini API error: {str(e)}"
        )

    # Step 9: Return final answer
    return {
        "filename": request.filename,
        "question": request.question,
        "answer": answer
    }