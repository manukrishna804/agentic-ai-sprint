import { useEffect, useRef, useState } from "react";

import Navbar from "./components/Navbar";
import Sidebar from "./components/Sidebar";
import UploadSection from "./components/UploadSection";
import ChatInterface from "./components/ChatInterface";
import MetricsPanel from "./components/MetricsPanel";

import { createSession, endSession } from "./services/api";

import "./App.css";

function App() {

    const [sessionId, setSessionId] = useState(null);
    const [document, setDocument] = useState(null);
    const [metrics, setMetrics] = useState(null);

    const [sessionLoading, setSessionLoading] = useState(true);
    const [sessionError, setSessionError] = useState("");

    const sessionCreated = useRef(false);

    // Create session when application starts.
    useEffect(() => {

        if (sessionCreated.current) return;

        sessionCreated.current = true;

        const initializeSession = async () => {

            try {

                const response = await createSession();

                setSessionId(response.session_id);

                console.log("Session created:", response.session_id);

            } catch (error) {

                console.error("Session creation failed:", error);

                setSessionError(
                    "Unable to connect to the server. Please refresh."
                );

            } finally {

                setSessionLoading(false);

            }
        };

        initializeSession();

    }, []);


    // Handle successful PDF upload.
    const handleUploadSuccess = (response) => {

        setDocument(response);
        setMetrics(null);

    };


    // End current session.
    const handleEndSession = async () => {

        if (!sessionId) return;

        try {

            await endSession(sessionId);

            console.log("Session deleted successfully.");

            setSessionId(null);
            setDocument(null);
            setMetrics(null);

            // Start a fresh session.
            const response = await createSession();

            setSessionId(response.session_id);

        } catch (error) {

            console.error("Session cleanup failed:", error);

            setSessionError(
                "Unable to end the session. Please try again."
            );

        }

    };


    if (sessionLoading) {

        return <div className="loading-screen">
            Initializing DocuMind AI...
        </div>;

    }


    if (sessionError && !sessionId) {

        return <div className="loading-screen">
            {sessionError}
        </div>;

    }


    return (

        <div className="app">

            <Navbar />

            <div className="layout">

                <Sidebar
                    onEndSession={handleEndSession}
                />

                <main className="main-content">

                    <div className="welcome-section">

                        <div>

                            <h1>Welcome to DocuMind AI</h1>

                            <p>
                                Your intelligent PDF assistant.
                                Upload documents and discover insights using AI.
                            </p>

                        </div>

                        <span className="ai-badge">
                            ✦ AI Powered
                        </span>

                    </div>


                    {sessionError && (
                        <p className="error-message">
                            {sessionError}
                        </p>
                    )}


                    <UploadSection
                        sessionId={sessionId}
                        onUploadSuccess={handleUploadSuccess}
                    />


                    <ChatInterface
                        document={document}
                        sessionId={sessionId}
                        onMetricsUpdate={setMetrics}
                    />


                    <MetricsPanel
                        metrics={metrics}
                    />

                </main>

            </div>

        </div>

    );

}

export default App;