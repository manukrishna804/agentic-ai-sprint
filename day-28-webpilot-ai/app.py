import streamlit as st
import asyncio
import json
import os
import pandas as pd

from browser_agent.security import validate_url
from browser_agent.planner import create_task_plan
from browser_agent.browser import execute_browser_task
from browser_agent.extractor import extract_structured_data


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="WebPilot AI",
    page_icon="🌐",
    layout="wide"
)


# ==========================================
# HEADER
# ==========================================

st.title("🌐 WebPilot AI")

st.caption(
    "AI-powered Intelligent Browser Automation Agent"
)

st.markdown(
    "Turn natural language instructions into automated "
    "browser actions and structured data."
)

st.divider()


# ==========================================
# USER INPUTS
# ==========================================

st.subheader("⚙️ Configure Browser Task")

url = st.text_input(
    "Website URL",
    placeholder="https://www.python.org"
)

instruction = st.text_area(
    "What should WebPilot do?",
    placeholder=(
        "Extract book titles, prices, availability "
        "and URLs from the website."
    ),
    height=120
)


# ==========================================
# EXECUTE BROWSER AGENT
# ==========================================

if st.button(
    "🚀 Execute Browser Agent",
    type="primary",
    use_container_width=True
):

    if not url or not instruction:

        st.warning(
            "Please provide both website URL and instructions."
        )

    elif not validate_url(url):

        st.error(
            "Invalid or unsafe URL. "
            "Please enter a valid public HTTP/HTTPS website."
        )

    else:

        try:

            # ==================================
            # EXECUTION PROGRESS
            # ==================================

            with st.status(
                "🤖 WebPilot AI is working...",
                expanded=True
            ) as status:

                # STEP 1: AI TASK PLANNING

                st.write(
                    "🧠 Generating AI execution plan..."
                )

                plan = create_task_plan(instruction)

                st.write(
                    "✅ AI execution plan generated."
                )

                with st.expander(
                    "📋 View AI Execution Plan"
                ):

                    st.json(plan)


                # STEP 2: BROWSER AUTOMATION

                st.write(
                    "🌐 Launching Playwright browser..."
                )

                browser_result = asyncio.run(
                    execute_browser_task(
                        url,
                        plan
                    )
                )

                st.write(
                    "✅ Browser execution completed."
                )


                # STEP 3: STRUCTURED EXTRACTION

                st.write(
                    "📊 Extracting structured information..."
                )

                extracted_data = extract_structured_data(
                    browser_result["content"],
                    plan["output_fields"]
                )

                item_count = len(
                    extracted_data.items
                )

                st.write(
                    f"✅ Successfully extracted {item_count} items."
                )


                # STEP 4: COMPLETION

                status.update(
                    label="WebPilot AI completed successfully!",
                    state="complete",
                    expanded=False
                )


            # ==================================
            # RESULTS
            # ==================================

            st.divider()

            st.subheader("📋 Extracted Results")

            data = extracted_data.model_dump()

            st.json(data)


            # ==================================
            # SUMMARY METRICS
            # ==================================

            st.subheader("📈 Extraction Summary")

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Items Extracted",
                    item_count
                )

            with col2:

                st.metric(
                    "Website",
                    browser_result["title"][:25]
                    if browser_result["title"]
                    else "Unknown"
                )

            with col3:

                st.metric(
                    "Status",
                    "Completed"
                )


            # ==================================
            # JSON DOWNLOAD
            # ==================================

            st.divider()

            st.subheader("📥 Download Results")

            json_data = json.dumps(
                data,
                indent=4,
                ensure_ascii=False
            )

            col1, col2 = st.columns(2)

            with col1:

                st.download_button(
                    label="⬇️ Download JSON",
                    data=json_data,
                    file_name="webpilot_results.json",
                    mime="application/json",
                    use_container_width=True
                )


            # ==================================
            # CSV DOWNLOAD
            # ==================================

            with col2:

                df = pd.DataFrame(
                    data["items"]
                )

                csv_data = df.to_csv(
                    index=False
                ).encode("utf-8-sig")

                st.download_button(
                    label="📊 Download CSV",
                    data=csv_data,
                    file_name="webpilot_results.csv",
                    mime="text/csv",
                    use_container_width=True
                )


            # ==================================
            # DATA TABLE
            # ==================================

            st.divider()

            st.subheader("📑 Data Preview")

            if not df.empty:

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info(
                    "No structured records were extracted."
                )


            # ==================================
            # BROWSER SCREENSHOT
            # ==================================

            screenshot_path = (
                browser_result.get("screenshot")
                or "outputs/screenshots/result.png"
            )

            if os.path.exists(screenshot_path):

                st.divider()

                st.subheader("📸 Browser Screenshot")

                st.image(
                    screenshot_path,
                    caption="Browser Execution Screenshot",
                    use_container_width=True
                )

            else:

                st.info(
                    "No screenshot was generated for this task."
                )


            # ==================================
            # WEBSITE INFORMATION
            # ==================================

            st.divider()

            st.subheader("🌐 Website Information")

            st.write(
                "**Website URL:**",
                browser_result["url"]
            )

            st.write(
                "**Page Title:**",
                browser_result["title"]
            )


            st.success(
                "🎉 WebPilot AI completed your task successfully!"
            )


        except Exception as e:

            st.error(
                f"Execution failed: {str(e)}"
            )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "WebPilot AI | Day 28 of 30-Day Agentic AI Sprint 🚀"
)