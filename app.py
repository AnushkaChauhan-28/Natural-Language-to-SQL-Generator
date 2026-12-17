import streamlit as st
import sys
import os
import sqlite3
import pandas as pd
import plotly.express as px

from datetime import datetime


# ==========================================
# 1. IMPORT PROJECT MODULES
# ==========================================

sys.path.append(
    os.path.join(os.path.dirname(__file__), "src")
)

from sql_generator import generate_sql, explain_sql
from sql_executor import execute_sql


# ==========================================
# 2. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI SQL Analytics Platform",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# 3. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main-title {
    font-size: 36px;
    font-weight: 700;
}

.subtitle {
    color: #808495;
    font-size: 16px;
}

div[data-testid="stMetric"] {
    background-color: #f0f2f6;
    padding: 18px;
    border-radius: 12px;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricLabel"],
div[data-testid="stMetric"] [data-testid="stMetricValue"],
div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
    color: #1f2937 !important;
}

.stButton button {
    border-radius: 8px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. QUERY HISTORY DATABASE
# ==========================================

HISTORY_DB = os.path.join(
    os.path.dirname(__file__),
    "query_history.db"
)


def initialize_history_db():

    connection = sqlite3.connect(HISTORY_DB)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS query_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            sql_query TEXT NOT NULL,
            execution_time TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_query(question, sql_query):

    connection = sqlite3.connect(HISTORY_DB)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO query_history
        (question, sql_query, execution_time)
        VALUES (?, ?, ?)
    """, (
        question,
        sql_query,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def get_query_history():

    connection = sqlite3.connect(HISTORY_DB)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, question, sql_query, execution_time
        FROM query_history
        ORDER BY id DESC
    """)

    history = cursor.fetchall()
    connection.close()

    return history


def clear_query_history():

    connection = sqlite3.connect(HISTORY_DB)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM query_history")

    connection.commit()
    connection.close()


initialize_history_db()


# ==========================================
# 5. SESSION STATE
# ==========================================

if "last_sql" not in st.session_state:
    st.session_state.last_sql = None

if "last_results" not in st.session_state:
    st.session_state.last_results = None

if "last_explanation" not in st.session_state:
    st.session_state.last_explanation = None

if "last_question" not in st.session_state:
    st.session_state.last_question = None

if "question_input" not in st.session_state:
    st.session_state.question_input = ""


# ==========================================
# 6. CHART RECOMMENDATION FUNCTION
# ==========================================

def recommend_chart(dataframe):

    numeric_columns = dataframe.select_dtypes(
        include="number"
    ).columns.tolist()

    date_columns = []

    for col in dataframe.columns:

        column_name = col.lower()

        if any(word in column_name for word in [
            "date", "month", "year", "time"
        ]):

            date_columns.append(col)

    categorical_columns = [
        col for col in dataframe.columns
        if col not in numeric_columns
        and col not in date_columns
    ]

    if date_columns and numeric_columns:

        return (
            "Line Chart",
            "Your result contains date or time information. "
            "A line chart is useful for showing trends."
        )

    if len(numeric_columns) >= 2:

        return (
            "Scatter Plot",
            "Your result contains multiple numerical columns. "
            "A scatter plot can show relationships between them."
        )

    if categorical_columns and numeric_columns:

        category = categorical_columns[0]

        unique_count = dataframe[category].nunique()

        column_name = category.lower()

        pie_keywords = [
            "payment", "method", "category", "segment", "type"
        ]

        if unique_count <= 5 and any(
            word in column_name for word in pie_keywords
        ):

            return (
                "Pie Chart",
                "Your result contains a small number of categories. "
                "A pie chart can show their proportions."
            )

        return (
            "Bar Chart",
            "A bar chart is suitable for comparing numerical "
            "values across categories."
        )

    return (
        "No Chart",
        "The result does not contain suitable columns "
        "for automatic chart recommendations."
    )


# ==========================================
# 7. SIDEBAR
# ==========================================

st.sidebar.title("📊 AI SQL Platform")

st.sidebar.caption("Intelligent Database Analytics")

st.sidebar.divider()

st.sidebar.subheader("Navigation")

page = st.sidebar.radio(
    "Choose a section",
    [
        "Dashboard",
        "SQL Generator",
        "Query History"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("Project Features")

st.sidebar.write("🤖 Gemini AI Integration")
st.sidebar.write("🗄️ MySQL Database")
st.sidebar.write("🔍 Dynamic Schema Detection")
st.sidebar.write("🔐 SQL Validation")
st.sidebar.write("📈 Interactive Charts")
st.sidebar.write("🧠 Automatic Chart Recommendations")
st.sidebar.write("📥 CSV Export")


# ==========================================
# 8. DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    st.markdown(
        '<p class="main-title">AI Analytics Dashboard</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Natural Language to SQL Generator</p>',
        unsafe_allow_html=True
    )

    st.divider()

    history = get_query_history()

    total_queries = len(history)

    total_records = 0

    if st.session_state.last_results is not None:
        total_records = len(st.session_state.last_results)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Queries Executed",
        total_queries
    )

    col2.metric(
        "Records in Latest Result",
        total_records
    )

    col3.metric(
        "AI Integration",
        "Active"
    )

    st.divider()

    st.subheader("Welcome to Your Analytics Platform")

    st.write("""
    This application converts natural language questions
    into SQL queries using Gemini AI and executes them
    directly on a MySQL database.
    """)

    st.subheader("What can you do?")

    col1, col2 = st.columns(2)

    with col1:

        st.info("""
        **🤖 Generate SQL**

        Ask questions in simple English and
        automatically generate SQL queries.
        """)

        st.info("""
        **🔐 Secure Execution**

        Validate SQL queries before executing
        them against your database.
        """)

    with col2:

        st.info("""
        **📊 Data Visualization**

        Create interactive charts from
        your query results.
        """)

        st.info("""
        **📥 Export Results**

        Download query results as CSV files.
        """)

    st.divider()

    st.subheader("Sample Questions")

    sample_questions = [
        "Which city has the highest revenue?",
        "What is the total revenue by payment method?",
        "Show the top 5 customers by spending.",
        "Show monthly revenue.",
        "Which product category has the most orders?"
    ]

    for sample in sample_questions:
        st.write("•", sample)


# ==========================================
# 9. SQL GENERATOR PAGE
# ==========================================

elif page == "SQL Generator":

    st.title("🤖 Natural Language to SQL")

    st.write(
        "Enter your question and let Gemini AI generate SQL."
    )

    st.divider()

    st.subheader("💡 Try a Suggested Question")

    suggested_questions = [
        "Which city has the highest revenue?",
        "Show the top 5 selling products.",
        "Which payment method generates the most revenue?",
        "What is the average order value?",
        "Which customers have placed the most orders?",
        "Show the total revenue generated in each month."
    ]

    suggestion_columns = st.columns(2)

    for index, suggestion in enumerate(suggested_questions):
        with suggestion_columns[index % 2]:
            if st.button(
                suggestion,
                key=f"smart_suggestion_{index}",
                use_container_width=True
            ):
                st.session_state.question_input = suggestion
                st.rerun()

    st.divider()

    question = st.text_area(
        "Enter your question",
        placeholder="Example: Which city has the highest revenue?",
        height=110,
        key="question_input"
    )

    if st.button("Generate SQL", type="primary"):

        if not question.strip():

            st.warning("Please enter a question.")

        else:

            st.session_state.last_sql = None
            st.session_state.last_results = None
            st.session_state.last_explanation = None
            st.session_state.last_question = question

            try:

                with st.spinner("Gemini is generating SQL..."):

                    sql_query = generate_sql(question)

                st.session_state.last_sql = sql_query

                with st.spinner("Executing SQL on MySQL..."):

                    results = execute_sql(sql_query)

                if results is None:

                    st.error(
                        "Query execution failed. "
                        "Please check the generated SQL."
                    )

                else:

                    st.session_state.last_results = results

                    save_query(question, sql_query)

                    st.success("SQL executed successfully!")

                    st.rerun()

            except Exception as error:

                st.error(f"Error: {error}")


    # ======================================
    # 10. DISPLAY GENERATED SQL
    # ======================================

    if st.session_state.last_sql:

        st.divider()

        st.subheader("Generated SQL Query")

        st.code(
            st.session_state.last_sql,
            language="sql"
        )


        # ==================================
        # 11. SQL EXPLANATION
        # ==================================

        if st.button("🤖 Explain This SQL"):

            try:

                with st.spinner("Gemini is explaining your SQL..."):

                    explanation = explain_sql(
                        st.session_state.last_sql
                    )

                    st.session_state.last_explanation = explanation

            except Exception as error:

                st.session_state.last_explanation = str(error)


        if st.session_state.last_explanation:

            st.subheader("AI-Powered SQL Explanation")

            st.info(
                st.session_state.last_explanation
            )


        # ==================================
        # 12. QUERY RESULTS
        # ==================================

        if st.session_state.last_results is not None:

            st.divider()

            st.subheader("📋 Query Results")

            if st.session_state.last_results:

                dataframe = pd.DataFrame(
                    st.session_state.last_results
                )

                # Convert numeric-looking columns

                for col in dataframe.columns:

                    converted = pd.to_numeric(
                        dataframe[col],
                        errors="coerce"
                    )

                    if converted.notna().all():

                        dataframe[col] = converted


                # Display results

                st.dataframe(
                    dataframe,
                    width="stretch"
                )

                st.success(
                    f"{len(dataframe)} records retrieved."
                )


                # ==================================
                # 13. CSV DOWNLOAD
                # ==================================

                csv_data = dataframe.to_csv(
                    index=False
                ).encode("utf-8")

                st.download_button(
                    label="📥 Download Results as CSV",
                    data=csv_data,
                    file_name="query_results.csv",
                    mime="text/csv"
                )


                # ==================================
                # 14. DATA VISUALIZATION
                # ==================================

                st.divider()

                st.subheader("📊 Data Visualization")

                if len(dataframe.columns) >= 2:

                    recommended_chart, reason = recommend_chart(
                        dataframe
                    )

                    st.success(
                        f"Recommended Chart: {recommended_chart}"
                    )

                    st.caption(reason)

                    numeric_columns = dataframe.select_dtypes(
                        include="number"
                    ).columns.tolist()

                    date_columns = [
                        col for col in dataframe.columns
                        if any(word in col.lower() for word in [
                            "date", "month", "year", "time"
                        ])
                    ]

                    categorical_columns = [
                        col for col in dataframe.columns
                        if col not in numeric_columns
                        and col not in date_columns
                    ]

                    chart_options = [
                        "Bar Chart",
                        "Line Chart",
                        "Pie Chart",
                        "Scatter Plot"
                    ]

                    default_index = (
                        chart_options.index(recommended_chart)
                        if recommended_chart in chart_options
                        else 0
                    )

                    chart_type = st.selectbox(
                        "Select Chart Type",
                        chart_options,
                        index=default_index
                    )

                    if chart_type == "Scatter Plot":

                        if len(numeric_columns) >= 2:

                            col1, col2 = st.columns(2)

                            with col1:

                                x_column = st.selectbox(
                                    "Select X-axis",
                                    numeric_columns
                                )

                            with col2:

                                y_options = [
                                    col for col in numeric_columns
                                    if col != x_column
                                ]

                                y_column = st.selectbox(
                                    "Select Y-axis",
                                    y_options
                                )

                            fig = px.scatter(
                                dataframe,
                                x=x_column,
                                y=y_column,
                                title=f"{y_column} vs {x_column}"
                            )

                            st.plotly_chart(
                                fig,
                                width="stretch"
                            )

                        else:

                            st.info(
                                "Scatter plots require at least "
                                "two numerical columns."
                            )

                    else:

                        x_options = list(dict.fromkeys(
                            categorical_columns + date_columns
                        ))

                        if numeric_columns and x_options:

                            col1, col2 = st.columns(2)

                            with col1:

                                x_column = st.selectbox(
                                    "Select Category / X-axis",
                                    x_options
                                )

                            with col2:

                                y_column = st.selectbox(
                                    "Select Numeric / Y-axis",
                                    numeric_columns
                                )

                            try:

                                if chart_type == "Bar Chart":

                                    fig = px.bar(
                                        dataframe,
                                        x=x_column,
                                        y=y_column,
                                        title=f"{y_column} by {x_column}"
                                    )

                                elif chart_type == "Line Chart":

                                    fig = px.line(
                                        dataframe,
                                        x=x_column,
                                        y=y_column,
                                        markers=True,
                                        title=f"{y_column} by {x_column}"
                                    )

                                else:

                                    fig = px.pie(
                                        dataframe,
                                        names=x_column,
                                        values=y_column,
                                        title=f"{y_column} Distribution"
                                    )

                                st.plotly_chart(
                                    fig,
                                    width="stretch"
                                )

                            except Exception as error:

                                st.warning(
                                    f"Unable to create chart: {error}"
                                )

                        else:

                            st.info(
                                "Suitable categorical and numerical "
                                "columns are not available for this chart."
                            )

                else:

                    st.info(
                        "At least two columns are required "
                        "for data visualization."
                    )

            else:

                st.info(
                    "Query executed successfully, "
                    "but no records were found."
                )


# ==========================================
# 15. QUERY HISTORY PAGE
# ==========================================

elif page == "Query History":

    st.title("🕘 Query History")

    st.write(
        "View your previously generated and executed SQL queries."
    )

    st.divider()

    history = get_query_history()

    if history:

        st.success(
            f"{len(history)} queries found."
        )

        for item in history:

            query_id, question, sql_query, execution_time = item

            with st.expander(question):

                st.caption(
                    f"Executed on: {execution_time}"
                )

                st.code(
                    sql_query,
                    language="sql"
                )

        st.divider()

        if st.button("Clear All Query History"):

            clear_query_history()

            st.success("Query history cleared.")

            st.rerun()

    else:

        st.info("No query history available yet.")


# ==========================================
# 16. FOOTER
# ==========================================

st.divider()

st.caption(
    "AI SQL Analytics Platform | "
    "Python | Gemini AI | MySQL | Streamlit | Plotly | SQLite"
)