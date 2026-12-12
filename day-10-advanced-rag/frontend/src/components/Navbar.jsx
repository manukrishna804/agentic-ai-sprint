function Navbar() {
    return (
        <nav className="navbar">

            <div className="brand">
                <span className="brand-icon">✦</span>
                <h2>DocuMind <span>AI</span></h2>
            </div>

            <div className="nav-right">
                <span className="status-indicator"></span>
                <span>AI Assistant</span>
                <div className="profile">MK</div>
            </div>

        </nav>
    );
}

export default Navbar;