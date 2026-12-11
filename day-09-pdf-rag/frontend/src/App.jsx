
import { useState } from "react";

import Navbar from "./components/Navbar";
import Sidebar from "./components/Sidebar";
import UploadSection from "./components/UploadSection";
import ChatInterface from "./components/ChatInterface";
import MetricsPanel from "./components/MetricsPanel";

import "./App.css";

function App() {

    const [document, setDocument] = useState(null);
    const [metrics, setMetrics] = useState(null);

    // Handle successful PDF upload
    const handleUploadSuccess = (response) => {
        setDocument(response);
        setMetrics(null);
    };

    return (

        <div className="app">

            <Navbar />

            <div className="layout">

                <Sidebar />

                <main className="main-content">

                    {/* Welcome Section */}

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


                    {/* PDF Upload */}

                    <UploadSection
                        onUploadSuccess={handleUploadSuccess}
                    />


                    {/* AI Chat Interface */}

                    <ChatInterface
                        document={document}
                        onMetricsUpdate={setMetrics}
                    />


                    {/* Performance Dashboard */}

                    <MetricsPanel
                        metrics={metrics}
                    />

                </main>

            </div>

        </div>

    );
}

export default App;
