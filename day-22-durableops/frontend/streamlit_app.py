import streamlit as st
import requests

# ==========================================
# CONFIGURATION
# ==========================================

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="DurableOps | AI Website Builder",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

WORKFLOW_STEPS = [
    ("generate_website", "Website Generation", "Creating HTML, CSS and JavaScript"),
    ("validate_website", "Code Validation", "Checking generated website files"),
    ("start_website", "Server Deployment", "Launching the local web server"),
    ("open_website", "Browser Launch", "Preparing your website for preview")
]

# ==========================================
# SESSION STATE
# ==========================================

if "execution_id" not in st.session_state:
    st.session_state.execution_id = None

if "workflow_status" not in st.session_state:
    st.session_state.workflow_status = "idle"


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #e2e8f0;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #172554, #312e81, #1e1b4b);
    padding: 35px;
    border-radius: 18px;
    border: 1px solid #3730a3;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 42px;
    color: #ffffff;
    margin-bottom: 5px;
}

.hero p {
    color: #cbd5e1;
    font-size: 16px;
}

.section-title {
    font-size: 23px;
    font-weight: 650;
    color: #f8fafc;
    margin-top: 20px;
    margin-bottom: 12px;
}

.step-card {
    background: #172033;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 17px;
    margin-bottom: 12px;
}

.step-completed {
    border-left: 4px solid #22c55e;
}

.step-running {
    border-left: 4px solid #3b82f6;
    background: #172b49;
}

.step-pending {
    border-left: 4px solid #475569;
}

.step-title {
    font-size: 16px;
    font-weight: 600;
    color: #f8fafc;
}

.step-description {
    color: #94a3b8;
    font-size: 13px;
    margin-top: 5px;
}

.status-label {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
}

.website-card {
    background: #172033;
    border: 1px solid #334155;
    padding: 25px;
    border-radius: 15px;
    margin-top: 15px;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 25px;
    font-size: 13px;
}

div[data-testid="stMetric"] {
    background: #172033;
    border: 1px solid #334155;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# API FUNCTIONS
# ==========================================

def start_workflow(user_request):

    try:
        response = requests.post(
            f"{API_URL}/workflow/start",
            json={"user_request": user_request},
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        st.session_state.execution_id = data["execution_id"]
        st.session_state.workflow_status = "starting"

        return True

    except requests.RequestException as error:
        st.error(f"Could not start workflow: {error}")
        return False


def get_status(execution_id):

    try:
        response = requests.get(
            f"{API_URL}/workflow/{execution_id}",
            timeout=5
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException as error:
        st.warning(f"Waiting for backend response: {error}")
        return None


def stop_workflow(execution_id):

    try:
        response = requests.post(
            f"{API_URL}/workflow/{execution_id}/stop",
            timeout=10
        )

        response.raise_for_status()

        st.success("Stop request submitted.")

    except requests.RequestException as error:
        st.error(f"Stop failed: {error}")


def resume_workflow(execution_id):

    try:
        response = requests.post(
            f"{API_URL}/workflow/{execution_id}/resume",
            timeout=10
        )

        response.raise_for_status()

        st.success("Resume request submitted.")

    except requests.RequestException as error:
        st.error(f"Resume failed: {error}")


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🌐 DurableOps</h1>
    <p>From natural language to a live website.</p>
    <p>
        Describe your idea. Let AI generate, validate and launch
        your website through a durable workflow.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# WEBSITE CREATION
# ==========================================

st.markdown(
    '<div class="section-title">🚀 Create a Website</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    st.markdown("#### What would you like to build?")

    user_request = st.text_area(
        "Website Description",
        placeholder="Describe the website you want to create...",
        height=120,
        label_visibility="collapsed"
    )

    st.caption(
        "Describe the layout, features, functionality or design you have in mind."
    )

    generate_col, info_col = st.columns([1, 2])

    with generate_col:

        generate_clicked = st.button(
            "✨ Generate Website",
            type="primary",
            use_container_width=True,
            disabled=not user_request.strip()
        )

    with info_col:

        st.caption(
            "AI will generate your website and launch it locally."
        )

    if generate_clicked:

        if start_workflow(user_request.strip()):
            st.rerun()


# ==========================================
# LIVE WORKFLOW MONITOR
# ==========================================

def render_workflow_monitor():

    execution_id = st.session_state.execution_id

    if not execution_id:
        st.info("Your workflow execution will appear here.")
        return

    status_data = get_status(execution_id)

    if not status_data:
        st.info("Waiting for workflow status...")
        return

    status = status_data.get("status", "starting")

    st.session_state.workflow_status = status

    current_step = status_data.get("current_step", 0)
    total_steps = status_data.get("total_steps", 4)

    completed_steps = status_data.get("completed_steps", [])

    st.markdown(
        '<div class="section-title">📊 Workflow Monitor</div>',
        unsafe_allow_html=True
    )

    # --------------------------------------
    # EXECUTION SUMMARY
    # --------------------------------------

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Execution Status",
        status.upper()
    )

    col2.metric(
        "Completed Stages",
        len(completed_steps)
    )

    col3.metric(
        "Total Stages",
        total_steps
    )

    st.caption(f"Execution ID: {execution_id}")

    # --------------------------------------
    # PROGRESS BAR
    # --------------------------------------

    progress = (
        len(completed_steps) / total_steps
        if total_steps else 0
    )

    st.progress(
        min(progress, 1.0),
        text=f"{int(progress * 100)}% completed"
    )

    # --------------------------------------
    # WORKFLOW STAGES
    # --------------------------------------

    st.markdown("#### Execution Pipeline")

    for index, (step, title, description) in enumerate(WORKFLOW_STEPS):

        if step in completed_steps:

            card_class = "step-completed"
            icon = "✅"
            label = "COMPLETED"

        elif (
            status in ["running", "starting"]
            and index == current_step
        ):

            card_class = "step-running"
            icon = "⚙️"
            label = "IN PROGRESS"

        elif status == "failed" and index == current_step:

            card_class = "step-running"
            icon = "❌"
            label = "FAILED"

        else:

            card_class = "step-pending"
            icon = "⏳"
            label = "PENDING"

        st.markdown(f"""
        <div class="step-card {card_class}">
            <div class="step-title">
                {icon} {title}
                <span style="float:right;font-size:11px;color:#94a3b8">
                    {label}
                </span>
            </div>
            <div class="step-description">
                {description}
            </div>
        </div>
        """, unsafe_allow_html=True)

    # --------------------------------------
    # WORKFLOW CONTROLS
    # --------------------------------------

    st.markdown("#### Workflow Controls")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "⏹ Stop Execution",
            disabled=status != "running",
            use_container_width=True
        ):

            stop_workflow(execution_id)
            st.rerun()

    with col2:

        if st.button(
            "▶ Resume Execution",
            disabled=status != "paused",
            type="primary",
            use_container_width=True
        ):

            resume_workflow(execution_id)
            st.rerun()

    # --------------------------------------
    # ERROR INFORMATION
    # --------------------------------------

    if status == "failed":

        st.error(
            f"Workflow failed: {status_data.get('error') or 'Unknown error'}"
        )

    elif status == "paused":

        st.warning("Workflow paused. Resume to continue.")

    # --------------------------------------
    # GENERATED WEBSITE
    # --------------------------------------

    if status == "completed":

        website_url = status_data.get("website_url")

        st.markdown(
            '<div class="section-title">🌍 Your Website is Ready!</div>',
            unsafe_allow_html=True
        )

        if website_url:

            st.success("Website successfully generated and hosted.")

            st.code(website_url)

            st.link_button(
                "🌐 Open Your Website",
                website_url,
                type="primary",
                use_container_width=True
            )

        else:

            st.warning(
                "Workflow completed, but the website URL is unavailable."
            )

    # --------------------------------------
    # GENERATED FILES
    # --------------------------------------

    generated_files = status_data.get("generated_files", [])

    if generated_files:

        with st.expander("📁 View Generated Files"):

            for filename in generated_files:
                st.write(f"📄 {filename}")


# ==========================================
# AUTOMATIC STATUS REFRESH
# ==========================================

st.divider()

@st.fragment(run_every="2s")
def live_monitor():

    render_workflow_monitor()


live_monitor()


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    DurableOps &nbsp;|&nbsp;
    LangGraph • Groq • FastAPI • SQLite • Streamlit
    <br><br>
    AI-powered website generation with durable workflow execution.
</div>
""", unsafe_allow_html=True)