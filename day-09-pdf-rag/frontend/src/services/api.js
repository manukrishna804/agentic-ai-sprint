import axios from "axios";

// FastAPI backend URL
const API = axios.create({
    baseURL: import.meta.env.VITE_API_URL || "http://localhost:8000",
    headers: {
        Accept: "application/json",
    },
});

// ------------------------------------
// 1. UPLOAD PDF
// ------------------------------------

export const uploadPDF = async (file) => {
    const formData = new FormData();

    formData.append("file", file);

    const response = await API.post(
        "/api/documents/upload",
        formData
    );

    return response.data;
};

// ------------------------------------
// 2. ASK QUESTION
// ------------------------------------

export const askQuestion = async (documentId, question) => {
    const response = await API.post(
        "/api/chat/ask",
        {
            document_id: documentId,
            question: question,
        }
    );

    return response.data;
};

export default API;