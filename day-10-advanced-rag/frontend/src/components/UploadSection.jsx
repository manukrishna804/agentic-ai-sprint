import { useRef, useState } from "react";
import { uploadPDF } from "../services/api";

function UploadSection({ sessionId, onUploadSuccess }) {

    const fileInputRef = useRef(null);

    const [file, setFile] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const handleFile = (selectedFile) => {

        if (!selectedFile) return;

        if (selectedFile.type !== "application/pdf") {
            setError("Please upload a PDF file.");
            return;
        }

        if (selectedFile.size > 20 * 1024 * 1024) {
            setError("PDF size must be below 20 MB.");
            return;
        }

        setError("");
        setFile(selectedFile);
    };

    const handleUpload = async () => {

        if (!file || !sessionId) return;

        try {

            setLoading(true);
            setError("");

            const response = await uploadPDF(file, sessionId);

            onUploadSuccess(response);

            setFile(null);

            if (fileInputRef.current) {
                fileInputRef.current.value = "";
            }

        } catch (err) {

            setError(
                err.response?.data?.detail ||
                "PDF upload failed. Please try again."
            );

        } finally {

            setLoading(false);

        }
    };

    return (

        <div className="upload-card">

            <div className="section-heading">
                <h3>Upload your document</h3>
                <p>Upload a PDF to start asking questions.</p>
            </div>

            <div
                className="drop-zone"
                onClick={() => fileInputRef.current?.click()}
                onDragOver={(e) => e.preventDefault()}
                onDrop={(e) => {
                    e.preventDefault();
                    handleFile(e.dataTransfer.files[0]);
                }}
            >

                <div className="upload-icon">↑</div>

                <h3>Drag and drop your PDF here</h3>

                <p>or click to browse files</p>

                <small>PDF files only · Maximum 20 MB</small>

                <input
                    ref={fileInputRef}
                    type="file"
                    accept=".pdf,application/pdf"
                    hidden
                    onChange={(e) => handleFile(e.target.files[0])}
                />

            </div>

            {file && (

                <div className="selected-file">

                    <span>📄</span>

                    <div>
                        <strong>{file.name}</strong>
                        <small>
                            {(file.size / 1024 / 1024).toFixed(2)} MB
                        </small>
                    </div>

                    <button
                        onClick={handleUpload}
                        disabled={loading || !sessionId}
                    >
                        {loading ? "Processing..." : "Upload PDF"}
                    </button>

                </div>

            )}

            {error && <p className="error-message">{error}</p>}

        </div>
    );
}

export default UploadSection;