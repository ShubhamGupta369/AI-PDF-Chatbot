
import { useState } from "react";
import "./App.css";

function App() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploadedFilename, setUploadedFilename] = useState("");
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  const API_URL = "http://127.0.0.1:8000";

  // PDF select karne ke liye
  const handleFileChange = (event) => {
    setSelectedFile(event.target.files[0]);
    setMessage("");
  };

  // PDF backend par upload karne ke liye
  const handleUpload = async () => {
    if (!selectedFile) {
      setMessage("Please select a PDF first.");
      return;
    }

    const formData = new FormData();
    formData.append("file", selectedFile);

    try {
      setLoading(true);
      setMessage("Uploading PDF...");

      const response = await fetch(`${API_URL}/upload-pdf`, {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "PDF upload failed");
      }

      setUploadedFilename(data.filename);
      setMessage(`PDF uploaded successfully: ${data.filename}`);
      setAnswer("");
    } catch (error) {
      setMessage(error.message);
    } finally {
      setLoading(false);
    }
  };

  // PDF se question poochne ke liye
  const handleAskQuestion = async () => {
    if (!uploadedFilename) {
      setMessage("Please upload a PDF first.");
      return;
    }

    if (!question.trim()) {
      setMessage("Please enter a question.");
      return;
    }

    try {
      setLoading(true);
      setAnswer("Generating answer...");

      const response = await fetch(`${API_URL}/ask-question`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          filename: uploadedFilename,
          question: question,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Question failed");
      }

      setAnswer(data.answer);
      setMessage("Answer generated successfully!");
    } catch (error) {
      setAnswer("");
      setMessage(error.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <h1>AI PDF Chatbot</h1>
      <p>Upload your PDF and ask questions about it.</p>

      <div className="upload-box">
        <h2>Upload PDF</h2>

        <input
          type="file"
          accept=".pdf,application/pdf"
          onChange={handleFileChange}
        />

        <button onClick={handleUpload} disabled={loading}>
          {loading ? "Please wait..." : "Upload PDF"}
        </button>
      </div>

      <div className="question-box">
        <h2>Ask a Question</h2>

        <input
          type="text"
          placeholder="Enter your question here..."
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
        />

        <button onClick={handleAskQuestion} disabled={loading}>
          {loading ? "Please wait..." : "Ask Question"}
        </button>
      </div>

      {message && <p className="status-message">{message}</p>}

      <div className="answer-box">
        <h2>AI Answer</h2>
        <p>{answer || "Your answer will appear here..."}</p>
      </div>
    </div>
  );
}

export default App;