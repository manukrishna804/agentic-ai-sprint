import axios from "axios";

const API = axios.create({
    baseURL: import.meta.env.VITE_API_URL || "http://localhost:8000",
    headers: {
        Accept: "application/json",
    },
});

// 1. CREATE SESSION
export const createSession = async () => {
    const response = await API.post("/api/sessions/create");
    return response.data;
};

// 2. UPLOAD PDF
export const uploadPDF = async (file, sessionId) => {
    const formData = new FormData();

    formData.append("file", file);
    formData.append("session_id", sessionId);

    const response = await API.post(
        "/api/documents/upload",
        formData
    );

    return response.data;
};

// 3. ASK QUESTION
export const askQuestion = async (sessionId, question) => {
    const response = await API.post(
        "/api/chat/ask",
        {
            session_id: sessionId,
            question: question,
        }
    );

    return response.data;
};

// 4. END SESSION
export const endSession = async (sessionId) => {
    const response = await API.post(
        "/api/sessions/end",
        {
            session_id: sessionId,
        }
    );

    return response.data;
};

export default API;