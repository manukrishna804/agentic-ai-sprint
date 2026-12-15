import streamlit as st
import pandas as pd

from app.database.manager import (
    get_tables,
    get_table_data,
    get_table_schema
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Data Analyst",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("📊 AI Data Analyst")

st.caption(
    "Your intelligent database assistant powered by Agentic AI"
)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a section",
    [
        "Dashboard",
        "Database Explorer",
        "AI Data Analyst"
    ]
)


# ==========================================
# DATABASE INFORMATION
# ==========================================

tables = get_tables()

total_tables = len(tables)

total_records = 0

for table in tables:
    records = get_table_data(table)
    total_records += len(records)


# ==========================================
# PAGE 1: DASHBOARD
# ==========================================

if page == "Dashboard":

    st.header("Dashboard Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Tables",
            total_tables
        )

    with col2:
        st.metric(
            "Total Records",
            total_records
        )

    with col3:
        st.metric(
            "Database Status",
            "Connected"
        )

    st.divider()

    st.subheader("Available Database Tables")

    if tables:

        st.dataframe(
            pd.DataFrame({
                "Table Name": tables
            }),
            use_container_width=True
        )

    else:

        st.info(
            "No tables available. Create your first table!"
        )


# ==========================================
# PAGE 2: DATABASE EXPLORER
# ==========================================

elif page == "Database Explorer":

    st.header("🗄️ Database Explorer")

    tab1, tab2, tab3 = st.tabs([
        "Create Table",
        "Insert Records",
        "View Tables"
    ])


    # ======================================
    # TAB 1: CREATE TABLE
    # ======================================

    with tab1:

        st.subheader("Create a New Table")

        table_name = st.text_input(
            "Table Name",
            placeholder="Example: employees"
        )

        num_columns = st.number_input(
            "Number of Columns",
            min_value=1,
            max_value=15,
            value=4,
            step=1
        )

        columns = {}

        st.write("### Define Columns")

        for i in range(int(num_columns)):

            col1, col2 = st.columns(2)

            with col1:

                column_name = st.text_input(
                    f"Column {i+1} Name",
                    key=f"column_name_{i}"
                )

            with col2:

                data_type = st.selectbox(
                    f"Column {i+1} Type",
                    [
                        "TEXT",
                        "INTEGER",
                        "REAL",
                        "NUMERIC"
                    ],
                    key=f"column_type_{i}"
                )

            if column_name.strip():

                columns[column_name.strip()] = data_type

        st.divider()

        if st.button(
            "Create Table",
            key="create_table_button"
        ):

            if not table_name.strip():

                st.error("Enter a table name.")

            elif len(columns) != int(num_columns):

                st.error("Please enter all column names.")

            elif len(set(columns.keys())) != int(num_columns):

                st.error("Column names must be unique.")

            else:

                try:

                    from app.database.manager import create_table

                    result = create_table(
                        table_name.strip(),
                        columns
                    )

                    st.success(result)

                    st.rerun()

                except Exception as e:

                    st.error(str(e))


    # ======================================
    # TAB 2: INSERT RECORDS
    # ======================================

    with tab2:

        st.subheader("Insert New Records")

        tables = get_tables()

        if tables:

            selected_table = st.selectbox(
                "Select Table",
                tables,
                key="insert_table"
            )

            schema = get_table_schema(selected_table)

            with st.form("insert_record_form"):

                st.write(
                    f"Enter values for {selected_table}"
                )

                record = {}

                for column in schema:

                    column_name = column["name"]

                    data_type = column["type"].upper()

                    value = st.text_input(
                        column_name,
                        key=f"insert_{selected_table}_{column_name}"
                    )

                    if value.strip():

                        if "INT" in data_type:

                            record[column_name] = int(value)

                        elif data_type in ["REAL", "NUMERIC"]:

                            record[column_name] = float(value)

                        else:

                            record[column_name] = value

                submitted = st.form_submit_button(
                    "Insert Record"
                )

                if submitted:

                    try:

                        if not record:

                            st.error(
                                "Enter at least one value."
                            )

                        else:

                            from app.database.manager import insert_record

                            record_id = insert_record(
                                selected_table,
                                record
                            )

                            st.success(
                                f"Record inserted successfully! ID: {record_id}"
                            )

                            st.rerun()

                    except (ValueError, TypeError) as e:

                        st.error(
                            f"Invalid input: {e}"
                        )

                    except Exception as e:

                        st.error(
                            f"Database error: {e}"
                        )

        else:

            st.info(
                "Create a table first."
            )


    # ======================================
    # TAB 3: VIEW TABLES
    # ======================================

    with tab3:

        st.subheader("Explore Database Tables")

        tables = get_tables()

        if tables:

            selected_table = st.selectbox(
                "Choose a Table",
                tables,
                key="view_table"
            )

            st.write(
                f"### {selected_table}"
            )

            schema = get_table_schema(
                selected_table
            )

            st.write("Table Structure")

            st.dataframe(
                pd.DataFrame(schema),
                use_container_width=True
            )

            records = get_table_data(
                selected_table,
                limit=1000
            )

            st.write("Table Records")

            if records:

                df = pd.DataFrame(records)

                st.dataframe(
                    df,
                    use_container_width=True
                )

                st.caption(
                    f"Showing {len(df)} records"
                )

            else:

                st.info(
                    "No records available."
                )

        else:

            st.info(
                "No tables available."
            )


# ==========================================
# PAGE 3: AI DATA ANALYST
# ==========================================

# ==========================================
# PAGE 3: AI DATA ANALYST
# ==========================================

elif page == "AI Data Analyst":

    import plotly.express as px

    from app.agent.sql_generator import generate_sql
    from app.agent.sql_validator import validate_sql
    from app.agent.query_executor import execute_sql

    # --------------------------------------
    # HEADER
    # --------------------------------------

    st.header("🤖 AI Data Analyst")

    st.caption(
        "Ask questions about your database and "
        "turn your data into meaningful insights."
    )

    st.divider()

    # --------------------------------------
    # QUESTION INPUT
    # --------------------------------------

    st.subheader("Ask your database")

    question = st.text_area(
        "Enter your question",
        placeholder=(
            "Example: Show the top 5 highest-paid employees "
            "or Compare average salary across departments"
        ),
        height=100,
        key="analyst_question"
    )

    analyze_button = st.button(
        "🚀 Generate Analysis",
        type="primary",
        use_container_width=True
    )

    # --------------------------------------
    # PROCESS QUERY
    # --------------------------------------

    if analyze_button:

        if not question.strip():

            st.warning("Please enter a question.")

        else:

            try:

                # STEP 1: GENERATE SQL

                # STEP 1: GENERATE SQL WITH CONVERSATION CONTEXT

                from app.agent.conversation import get_history

                conversation_history = get_history()

                with st.spinner("🤖 AI is understanding your question..."):

                    sql_query = generate_sql(
                    question,
                    conversation_history=conversation_history
                )

                # STEP 2: VALIDATE SQL

                is_valid, message = validate_sql(sql_query)

                if not is_valid:

                    st.error(f"SQL validation failed: {message}")

                else:

                    # STEP 3: EXECUTE SQL

                    with st.spinner("⚡ Executing database query..."):

                        results = execute_sql(sql_query)

                    # Store successful analysis
                    # Store successful analysis
                    st.session_state["analysis_question"] = question
                    st.session_state["analysis_sql"] = sql_query
                    st.session_state["analysis_results"] = results

                    st.session_state["analysis_status"] = "Success"

# Save conversation history
                    from app.agent.conversation import add_to_history

                    add_to_history(
                    question,
                    sql_query,
                    results
                )

            except Exception as error:

                st.session_state["analysis_status"] = "Error"

                st.error(f"Analysis failed: {error}")

    # --------------------------------------
    # DISPLAY ANALYSIS
    # --------------------------------------

    if "analysis_results" in st.session_state:

        results = st.session_state["analysis_results"]

        st.divider()

        st.subheader("📌 Analysis Overview")

        if results:

            df = pd.DataFrame(results)

            # ----------------------------------
            # KPI CARDS
            # ----------------------------------

            total_rows = len(df)
            total_columns = len(df.columns)

            numeric_columns = df.select_dtypes(
                include="number"
            ).columns.tolist()

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Records Returned",
                    total_rows
                )

            with col2:

                st.metric(
                    "Columns",
                    total_columns
                )

            with col3:

                st.metric(
                    "Numeric Fields",
                    len(numeric_columns)
                )

            # ----------------------------------
            # SMART SUMMARY
            # ----------------------------------

            if numeric_columns:

                st.markdown("### 📈 Key Metrics")

                metric_columns = st.columns(
                    min(len(numeric_columns), 4)
                )

                for index, column in enumerate(
                    numeric_columns[:4]
                ):

                    value = df[column].mean()

                    metric_columns[index].metric(
                        f"Average {column.replace('_', ' ').title()}",
                        f"{value:,.2f}"
                    )

            st.divider()

            # ----------------------------------
            # RESULTS TABLE
            # ----------------------------------

            st.subheader("📋 Query Results")

            st.caption(
                f"Showing {total_rows} records returned by your query."
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True,
                height=350
            )

            # DOWNLOAD RESULTS

            csv_data = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="⬇️ Download Results as CSV",
                data=csv_data,
                file_name="query_results.csv",
                mime="text/csv"
            )

            st.divider()

            # ----------------------------------
            # DATA VISUALIZATION
            # ----------------------------------

            st.subheader("📊 Data Visualization")

            categorical_columns = df.select_dtypes(
                exclude="number"
            ).columns.tolist()

            numeric_columns = df.select_dtypes(
                include="number"
            ).columns.tolist()

            if numeric_columns:

                chart_options = [
                    "Bar Chart",
                    "Line Chart",
                    "Pie Chart",
                    "Scatter Plot",
                    "Histogram"
                ]

                chart_type = st.selectbox(
                    "Choose visualization",
                    chart_options,
                    key="chart_type"
                )

                if chart_type == "Histogram":

                    selected_column = st.selectbox(
                        "Select numerical column",
                        numeric_columns,
                        key="hist_column"
                    )

                    fig = px.histogram(
                        df,
                        x=selected_column,
                        title=f"Distribution of {selected_column}",
                        template="plotly_white"
                    )

                elif categorical_columns:

                    col1, col2 = st.columns(2)

                    with col1:

                        x_column = st.selectbox(
                            "Category / X-axis",
                            categorical_columns,
                            key="chart_x"
                        )

                    with col2:

                        y_column = st.selectbox(
                            "Numerical value / Y-axis",
                            numeric_columns,
                            key="chart_y"
                        )

                    if chart_type == "Bar Chart":

                        fig = px.bar(
                            df,
                            x=x_column,
                            y=y_column,
                            title=f"{y_column} by {x_column}",
                            template="plotly_white",
                            text_auto=".2s"
                        )

                    elif chart_type == "Line Chart":

                        fig = px.line(
                            df,
                            x=x_column,
                            y=y_column,
                            markers=True,
                            title=f"{y_column} by {x_column}",
                            template="plotly_white"
                        )

                    elif chart_type == "Pie Chart":

                        fig = px.pie(
                            df,
                            names=x_column,
                            values=y_column,
                            title=f"{y_column} Distribution",
                            hole=0.4
                        )

                    elif chart_type == "Scatter Plot":

                        fig = px.scatter(
                            df,
                            x=x_column,
                            y=y_column,
                            title=f"{y_column} vs {x_column}",
                            template="plotly_white",
                            hover_data=df.columns.tolist()
                        )

                else:

                    st.info(
                        "This result contains only numerical columns. "
                        "Try the Histogram visualization."
                    )

                    fig = None

                if fig is not None:

                    fig.update_layout(
                        height=450,
                        margin=dict(l=20, r=20, t=60, b=20)
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

            else:

                st.info(
                    "No numerical columns found for visualization."
                )

            st.divider()

            # ----------------------------------
            # AI-GENERATED BUSINESS INSIGHTS
            # ----------------------------------

            st.divider()
            st.subheader("🧠 AI-Generated Insights")
            st.caption(
                "Get a concise explanation of patterns in the query results."
            )

            if st.button(
                "✨ Generate Business Insights",
                use_container_width=True,
                key="generate_business_insights"
            ):
                try:
                    from app.agent.insight_generator import generate_insights

                    with st.spinner("AI is analyzing the query results..."):
                        insights = generate_insights(
                            st.session_state["analysis_question"],
                            st.session_state["analysis_sql"],
                            results
                        )

                    st.session_state["ai_insights"] = insights
                    st.session_state["ai_insights_for_question"] = (
                        st.session_state["analysis_question"]
                    )

                except Exception as error:
                    st.error(f"Insight generation failed: {error}")

            # Do not show stale insights after the user runs a new question.
            if (
                st.session_state.get("ai_insights")
                and st.session_state.get("ai_insights_for_question")
                == st.session_state.get("analysis_question")
            ):
                with st.container(border=True):
                    st.markdown(st.session_state["ai_insights"])

            # ----------------------------------
            # SQL QUERY DETAILS
            # ----------------------------------

            with st.expander("🔍 View Generated SQL"):

                st.success("SQL validation successful.")

                st.code(
                    st.session_state["analysis_sql"],
                    language="sql"
                )

            # ----------------------------------
            # ANALYSIS INFORMATION
            # ----------------------------------

            with st.expander("ℹ️ Analysis Information"):

                st.write(
                    "**Your Question:**",
                    st.session_state["analysis_question"]
                )

                st.write(
                    "**Execution Status:** Success"
                )

                st.write(
                    "**Rows Returned:**",
                    total_rows
                )

                st.write(
                    "**Columns Returned:**",
                    total_columns
                )

        else:

            st.warning(
                "The query executed successfully, "
                "but no records were found."
            )# ----------------------------------
# CHAT HISTORY
# ----------------------------------

st.divider()

st.subheader("💬 Conversation History")

from app.agent.conversation import (
    get_history,
    clear_history
)

history = get_history()

col1, col2 = st.columns([4, 1])

with col1:
    st.caption(
        f"You have {len(history)} previous analyses."
    )

with col2:

    if st.button(
        "🗑️ Clear History",
        key="clear_chat_history"
    ):

        clear_history()

        st.session_state.pop("analysis_results", None)
        st.session_state.pop("analysis_question", None)
        st.session_state.pop("analysis_sql", None)
        st.session_state.pop("ai_insights", None)
        st.session_state.pop("ai_insights_for_question", None)

        st.rerun()


if history:

    for index, entry in enumerate(reversed(history)):

        with st.expander(
            f"Q{len(history) - index}: {entry['question']}"
        ):

            st.caption(
                f"Date: {entry['timestamp']}"
            )

            st.write("**Your Question:**")
            st.write(entry["question"])

            st.write("**Generated SQL:**")

            st.code(
                entry["sql"],
                language="sql"
            )

            st.write("**Query Results:**")

            if entry["results"]:

                history_df = pd.DataFrame(
                    entry["results"]
                )

                st.dataframe(
                    history_df,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info("No records returned.")

else:

    st.info(
        "No conversation history yet. "
        "Ask your first question to get started!"
    )