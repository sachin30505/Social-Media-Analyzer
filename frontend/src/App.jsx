import { useState } from "react";
import axios from "axios";
import "./App.css";
import UploadBox from "./components/UploadBox";
import ResultCard from "./components/ResultCard";

const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

function App() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const handleUpload = async (file) => {
    const formData = new FormData(); formData.append("file", file);
    try { setLoading(true); setResult(null); setError(""); const response = await axios.post(`${API_URL}/analyze`, formData); setResult(response.data); }
    catch (err) { setError(err.response?.data?.detail || "Something went wrong while analyzing the file."); }
    finally { setLoading(false); }
  };
  return <main className="app"><div className="container">
    <div className="eyebrow">CONTENT INTELLIGENCE</div><h1>Make every post work harder.</h1>
    <p className="subtitle">Turn a post, brief, or screenshot into clear engagement recommendations in seconds.</p>
    <UploadBox onUpload={handleUpload} disabled={loading} />
    <div className="feature-list"><span>PDF text extraction</span><span>Image OCR</span><span>Private processing</span></div>
    {loading && <div className="loading"><div className="spinner" /><p>Reading and analyzing your content...</p></div>}
    {result?.success && <ResultCard result={result} />}{error && <div className="error-box" role="alert">{error}</div>}
  </div></main>;
}
export default App;
