
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { useState, useEffect } from "react";
import { askQuestion } from "../services/api";

function ChatInterface({ document, onMetricsUpdate }) {

    const [question, setQuestion] = useState("");
    const [messages, setMessages] = useState([]);
    const [loading, setLoading] = useState(false);

    // Reset conversation when a different document is uploaded
    useEffect(() => {
        setMessages([]);
        setQuestion("");

        if (onMetricsUpdate) {
            onMetricsUpdate(null);
        }
    }, [document?.document_id]);


    // Clear chat history
    const handleClearChat = () => {
        setMessages([]);
        setQuestion("");

        if (onMetricsUpdate) {
            onMetricsUpdate(null);
        }
    };


    // Submit question to RAG pipeline
    const handleSubmit = async (e) => {

        e.preventDefault();

        if (!question.trim() || !document || loading) return;

        const currentQuestion = question.trim();

        // Add user message
        setMessages((prev) => [
            ...prev,
            {
                role: "user",
                content: currentQuestion,
            },
        ]);

        setQuestion("");
        setLoading(true);

        try {

            // Call FastAPI RAG API
            const response = await askQuestion(
                document.document_id,
                currentQuestion
            );

            // Add AI response
            setMessages((prev) => [
                ...prev,
                {
                    role: "assistant",
                    content: response.answer,
                    sources: response.sources || [],
                },
            ]);

            // Update performance metrics
            if (onMetricsUpdate) {
                onMetricsUpdate(response.metrics || {});
            }

        } catch (error) {

            console.error("Question answering error:", error);

            setMessages((prev) => [
                ...prev,
                {
                    role: "assistant",
                    content:
                        error.response?.data?.detail ||
                        "Unable to process your question. Please try again.",
                    sources: [],
                },
            ]);

        } finally {
            setLoading(false);
        }
    };


    return (

        <div className="chat-card">

            <div className="section-heading">
                <h3>Ask your document</h3>
                <p>Get answers directly from your uploaded PDF.</p>
            </div>

            {!document ? (

                <div className="empty-chat">
                    <span>✦</span>
                    <h3>No document selected</h3>
                    <p>Upload a PDF to start your conversation.</p>
                </div>

            ) : (

                <>

                    {/* Uploaded document information */}

                    <div className="document-status">

                        <span>📄</span>

                        <div>
                            <strong>{document.filename}</strong>

                            <small>
                                {document.total_pages} pages · Ready
                            </small>
                        </div>

                        <span className="ready-badge">
                            Indexed
                        </span>

                        {/* Clear Chat Button */}

                        {messages.length > 0 && (

                            <button
                                className="clear-chat-btn"
                                onClick={handleClearChat}
                                type="button"
                            >
                                Clear Chat
                            </button>

                        )}

                    </div>


                    {/* Chat messages */}

                    <div className="chat-messages">

                        {messages.length === 0 && !loading && (

                            <div className="empty-chat">

                                <span>✦</span>

                                <h3>Your AI assistant is ready!</h3>

                                <p>
                                    Ask anything about your document.
                                </p>

                            </div>

                        )}


                        {messages.map((message, index) => (

                            <div
                                key={index}
                                className={`message ${message.role}`}
                            >

                                <div className="message-label">

                                    {message.role === "user"
                                        ? "You"
                                        : "DocuMind AI"}

                                </div>


                                {/* Markdown Answer Rendering */}

                                <div className="message-content">

                                    {message.role === "assistant" ? (

                                        <ReactMarkdown
                                            remarkPlugins={[remarkGfm]}
                                        >
                                            {message.content}
                                        </ReactMarkdown>

                                    ) : (

                                        message.content

                                    )}

                                </div>


                                {/* PDF Page Citations */}

                                {message.sources?.length > 0 && (

                                    <div className="message-sources">

                                        <strong>Sources</strong>

                                        {message.sources.map(
                                            (source, sourceIndex) => (

                                                <div key={sourceIndex}>

                                                    📄 {source.filename}
                                                    {" — Page "}
                                                    {source.page_number}

                                                </div>

                                            )
                                        )}

                                    </div>

                                )}

                            </div>

                        ))}


                        {/* Loading Indicator */}

                        {loading && (

                            <div className="message assistant">

                                <div className="message-label">
                                    DocuMind AI
                                </div>

                                <div className="message-content">
                                    Analyzing your document...
                                </div>

                            </div>

                        )}

                    </div>


                    {/* Question Input */}

                    <form
                        className="chat-input"
                        onSubmit={handleSubmit}
                    >

                        <input
                            type="text"
                            placeholder="Ask a question about your PDF..."
                            value={question}
                            onChange={(e) => setQuestion(e.target.value)}
                            disabled={loading}
                        />

                        <button
                            type="submit"
                            disabled={loading || !question.trim()}
                        >

                            {loading ? "..." : "↑"}

                        </button>

                    </form>

                </>

            )}

        </div>

    );

}

export default ChatInterface;
