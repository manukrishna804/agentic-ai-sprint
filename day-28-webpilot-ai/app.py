import streamlit as st
import asyncio
import json
import os

from browser_agent.security import validate_url
from browser_agent.planner import create_task_plan
from browser_agent.browser import execute_browser_task
from browser_agent.extractor import extract_structured_data


# ---------------------------------
# Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="WebPilot AI",
    page_icon="🌐",
    layout="wide"
)


# ---------------------------------
# Application Header
# ---------------------------------

st.title("🌐 WebPilot AI")
st.caption("AI-powered Intelligent Browser Automation Agent")

st.divider()


# ---------------------------------
# User Inputs
# ---------------------------------

st.subheader("Configure Browser Task")

url = st.text_input(
    "Website URL",
    placeholder="https://www.python.org"
)

instruction = st.text_area(
    "What should WebPilot do?",
    placeholder="Search for Python courses and extract their titles and descriptions."
)


# ---------------------------------
# Execute Browser Agent
# ---------------------------------

if st.button("🚀 Execute Browser Agent", type="primary"):

    if not url or not instruction:
        st.warning("Please provide both URL and instructions.")

    elif not validate_url(url):
        st.error(
            "Invalid or unsafe URL. "
            "Please enter a valid public HTTP/HTTPS website."
        )

    else:

        try:

            # Execution progress panel
            with st.status(
                "🤖 WebPilot AI is working...",
                expanded=True
            ) as status:

                # Step 1: AI Planning
                st.write("🧠 Generating AI execution plan...")

                plan = create_task_plan(instruction)

                st.write("✅ Execution plan generated.")

                # Display execution plan
                with st.expander("View AI Execution Plan"):
                    st.json(plan)

                # Step 2: Browser Execution
                st.write("🌐 Launching browser and navigating...")

                browser_result = asyncio.run(
                    execute_browser_task(url, plan)
                )

                st.write("✅ Browser execution completed.")

                # Step 3: Structured Extraction
                st.write("📊 Extracting structured information...")

                extracted_data = extract_structured_data(
                    browser_result["content"],
                    plan["output_fields"]
                )

                item_count = len(extracted_data.items)

                st.write(
                    f"✅ Successfully extracted {item_count} items."
                )

                # Complete status
                status.update(
                    label="WebPilot AI completed successfully!",
                    state="complete",
                    expanded=False
                )

            # ---------------------------------
            # Extracted Results
            # ---------------------------------

            st.divider()

            st.subheader("📋 Extracted Results")

            data = extracted_data.model_dump()

            st.json(data)

            # ---------------------------------
            # Download JSON
            # ---------------------------------

            json_data = json.dumps(
                data,
                indent=4
            )

            st.download_button(
                "⬇️ Download JSON",
                json_data,
                file_name="webpilot_results.json",
                mime="application/json"
            )

            # ---------------------------------
            # Browser Screenshot
            # ---------------------------------

            screenshot_path = "outputs/screenshots/result.png"

            if os.path.exists(screenshot_path):

                st.subheader("📸 Browser Screenshot")

                st.image(
                    screenshot_path,
                    caption="Browser Execution Screenshot",
                    use_container_width=True
                )

            else:
                st.info("No browser screenshot was generated for this task.")

            # ---------------------------------
            # Website Information
            # ---------------------------------

            st.divider()

            st.subheader("🌐 Website Information")

            col1, col2 = st.columns(2)

            with col1:
                st.write("**Website URL:**")
                st.write(browser_result["url"])

            with col2:
                st.write("**Page Title:**")
                st.write(browser_result["title"])

        except Exception as e:

            st.error(f"Execution failed: {str(e)}")