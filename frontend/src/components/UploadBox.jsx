import { useState } from "react";
function UploadBox({ onUpload, disabled }) {
  const [selectedFile, setSelectedFile] = useState(null); const [dragging, setDragging] = useState(false);
  const handleFile = (file) => { if (file && /\.(pdf|png|jpe?g|webp)$/i.test(file.name)) setSelectedFile(file); };
  return <section className="upload-section"><div className={`drop-zone ${dragging ? "is-dragging" : ""}`} onDrop={(e) => { e.preventDefault(); setDragging(false); handleFile(e.dataTransfer.files[0]); }} onDragOver={(e) => { e.preventDefault(); setDragging(true); }} onDragLeave={() => setDragging(false)}>
    <div className="upload-icon" aria-hidden="true">+</div><p className="upload-title">Drop your document here</p><p className="upload-hint">PDF, PNG, JPG, or WEBP &middot; Maximum 10 MB</p>
    <input type="file" id="fileInput" accept=".pdf,.png,.jpg,.jpeg,.webp" hidden onChange={(e) => handleFile(e.target.files[0])} /><label htmlFor="fileInput" className="browse-btn">Choose file</label>
    {selectedFile && <div className="file-name"><span>Ready</span>{selectedFile.name}</div>}</div>
    <button className="analyze-btn" disabled={!selectedFile || disabled} onClick={() => onUpload(selectedFile)}>{disabled ? "Analyzing..." : "Analyze content"}</button></section>;
}
export default UploadBox;
