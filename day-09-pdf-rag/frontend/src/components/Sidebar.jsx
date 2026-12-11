function Sidebar() {

    return (
        <aside className="sidebar">

            <div className="sidebar-menu">

                <p className="menu-heading">WORKSPACE</p>

                <div className="menu-item active">
                    <span>▦</span>
                    Dashboard
                </div>

                <div className="menu-item">
                    <span>▤</span>
                    Documents
                </div>

                <div className="menu-item">
                    <span>◉</span>
                    AI Chat
                </div>

                <p className="menu-heading">ANALYTICS</p>

                <div className="menu-item">
                    <span>▥</span>
                    Performance
                </div>

            </div>

            <div className="sidebar-bottom">
                <p>DocuMind AI</p>
                <small>Powered by RAG Technology</small>
            </div>

        </aside>
    );
}

export default Sidebar;