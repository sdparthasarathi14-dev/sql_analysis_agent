import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os
import re

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="SQL Data Analysis Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOAD ENV ---------------- #
load_dotenv()

# ---------------- CUSTOM CSS ---------------- #
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #111827, #1e293b);
    color: white;
    font-family: 'Segoe UI', sans-serif;
}

/* Hide Streamlit Branding */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020617, #0f172a);
    border-right: 1px solid rgba(255,255,255,0.1);
}

/* Sidebar Text */
section[data-testid="stSidebar"] * {
    color: white !important;
}

/* Sidebar Cards */
.sidebar-card {
    background: rgba(255,255,255,0.08);
    padding: 18px;
    border-radius: 18px;
    margin-bottom: 20px;
    border: 1px solid rgba(255,255,255,0.08);
}

/* Main Title */
.main-title {
    text-align: center;
    font-size: 62px;
    font-weight: 800;
    background: linear-gradient(to right, #38bdf8, #60a5fa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-top: 10px;
}

/* Subtitle */
.sub-title {
    text-align: center;
    color: #cbd5e1;
    font-size: 22px;
    margin-bottom: 40px;
}

/* Upload Section */
.upload-section {
    background: rgba(255,255,255,0.06);
    padding: 30px;
    border-radius: 24px;
    margin-bottom: 30px;
    border: 1px solid rgba(255,255,255,0.08);
}

/* File Uploader Main Box */
[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.04);
    border-radius: 20px;
    padding: 20px;
    border: 2px dashed #38bdf8;
}

/* File Upload Text */
[data-testid="stFileUploader"] * {
    color: white !important;
    font-size: 16px !important;
}

/* Browse Button */
[data-testid="stFileUploader"] button {
    background: linear-gradient(to right, #06b6d4, #2563eb) !important;
    color: white !important;
    border-radius: 12px !important;
    border: none !important;
    padding: 10px 18px !important;
    font-weight: bold !important;
    transition: 0.3s;
}

/* Browse Button Hover */
[data-testid="stFileUploader"] button:hover {
    background: linear-gradient(to right, #2563eb, #06b6d4) !important;
    transform: scale(1.03);
}

/* Uploaded File Box */
[data-testid="stFileUploaderFile"] {
    background-color: #1e293b !important;
    color: white !important;
    border-radius: 14px !important;
    border: 1px solid #38bdf8 !important;
    padding: 10px !important;
}

/* Metrics */
.metric-card {
    background: linear-gradient(135deg, #2563eb, #06b6d4);
    padding: 28px;
    border-radius: 22px;
    text-align: center;
    color: white;
    box-shadow: 0px 6px 20px rgba(0,0,0,0.3);
}

.metric-card h1 {
    font-size: 42px;
    margin-bottom: 10px;
}

.metric-card p {
    font-size: 18px;
}

/* Question Box */
.question-box {
    background: linear-gradient(135deg, #1d4ed8, #2563eb);
    padding: 25px;
    border-radius: 22px;
    margin-top: 25px;
    margin-bottom: 20px;
}

/* Text Area */
.stTextArea textarea {
    background: #f8fafc !important;
    color: #111827 !important;
    border-radius: 18px !important;
    border: 2px solid #38bdf8 !important;
    font-size: 18px !important;
    padding: 18px !important;
    min-height: 140px !important;
}

/* Placeholder */
.stTextArea textarea::placeholder {
    color: #6b7280 !important;
}

/* Buttons */
div.stButton > button {
    width: 100%;
    background: linear-gradient(to right, #06b6d4, #2563eb);
    color: white;
    font-size: 20px;
    font-weight: bold;
    padding: 15px;
    border-radius: 18px;
    border: none;
    transition: 0.3s;
}

div.stButton > button:hover {
    transform: scale(1.02);
    background: linear-gradient(to right, #2563eb, #06b6d4);
}

/* Dataframe */
[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 18px;
    padding: 10px;
}

/* Code Block */
pre {
    border-radius: 15px !important;
}

/* Welcome Box */
.welcome-box {
    background: rgba(255,255,255,0.08);
    padding: 60px;
    border-radius: 25px;
    text-align: center;
    margin-top: 20px;
    border: 1px solid rgba(255,255,255,0.08);
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #
st.markdown("""
<div class="main-title">
🤖 SQL Data Analysis Agent
</div>

<div class="sub-title">
Upload CSV ➜ Ask Questions ➜ Generate SQL ➜ Visualize Insights 📊
</div>
""", unsafe_allow_html=True)

# ---------------- LOAD LLM ---------------- #
try:

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model_name="llama-3.1-8b-instant",
        temperature=0
    )

except Exception as e:
    st.error(f"Groq API Error: {e}")

# ---------------- SIDEBAR ---------------- #
with st.sidebar:

    st.markdown("""
    <div class="sidebar-card">
        <h2>⚡ Features</h2>
        <hr>
        <h4>✅ Upload CSV Dataset</h4>
        <h4>✅ AI SQL Generator</h4>
        <h4>✅ Smart Data Analysis</h4>
        <h4>✅ Interactive Charts</h4>
        <h4>✅ Download Results</h4>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-card">
        <h3>🛠 Tech Stack</h3>
        <hr>
        <p>🔹 Streamlit</p>
        <p>🔹 Groq LLM</p>
        <p>🔹 SQLite</p>
        <p>🔹 Plotly</p>
        <p>🔹 Pandas</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- FILE UPLOAD ---------------- #
st.markdown('<div class="upload-section">', unsafe_allow_html=True)

st.markdown("## 📂 Upload Your CSV Dataset")

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- MAIN APP ---------------- #
if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.success("✅ CSV Uploaded Successfully!")

    # ---------------- METRICS ---------------- #
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h1>{df.shape[0]}</h1>
            <p>Total Rows</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <h1>{df.shape[1]}</h1>
            <p>Total Columns</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <h1>{df.isnull().sum().sum()}</h1>
            <p>Missing Values</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------------- DATA PREVIEW ---------------- #
    st.subheader("📊 Dataset Preview")

    st.dataframe(df.head(10), use_container_width=True)

    # ---------------- DATABASE ---------------- #
    conn = sqlite3.connect(":memory:")
    df.to_sql("data", conn, index=False, if_exists="replace")

    # ---------------- QUESTION SECTION ---------------- #
    st.markdown("""
    <div class="question-box">
        <h2>💬 Ask Questions About Your Dataset</h2>
    </div>
    """, unsafe_allow_html=True)

    user_question = st.text_area(
        "",
        placeholder="Example: Which region has the highest smoker count?"
    )

    # ---------------- BUTTON ---------------- #
    if st.button("🚀 Generate SQL Analysis"):

        if user_question.strip() == "":
            st.warning("⚠️ Please enter a question.")

        else:

            with st.spinner("🤖 AI is analyzing your dataset..."):

                schema = ", ".join(df.columns)

                prompt = f"""
                You are an expert SQL assistant.

                Table Name: data

                Columns:
                {schema}

                Convert the following question into SQLite SQL query.

                Return ONLY SQL query.

                Question:
                {user_question}
                """

                response = llm.invoke(prompt)

                sql_query = response.content.strip()

                sql_query = re.sub(
                    r"```sql|```",
                    "",
                    sql_query
                ).strip()

                # ---------------- SQL QUERY ---------------- #
                st.subheader("📝 Generated SQL Query")

                st.code(sql_query, language="sql")

                # ---------------- EXECUTE QUERY ---------------- #
                result_df = pd.read_sql_query(sql_query, conn)

                # ---------------- RESULTS ---------------- #
                st.subheader("📈 Query Results")

                st.dataframe(result_df, use_container_width=True)

                # ---------------- VISUALIZATION ---------------- #
                st.subheader("📊 Interactive Visualization")

                if result_df.shape[1] >= 2:

                    numeric_cols = result_df.select_dtypes(
                        include='number'
                    ).columns

                    if len(numeric_cols) > 0:

                        x_col = result_df.columns[0]
                        y_col = numeric_cols[0]

                        fig = px.bar(
                            result_df,
                            x=x_col,
                            y=y_col,
                            text_auto=True,
                            template="plotly_dark",
                            title=f"{y_col} by {x_col}"
                        )

                        fig.update_layout(
                            height=550,
                            title_x=0.35
                        )

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

                # ---------------- DOWNLOAD ---------------- #
                csv = result_df.to_csv(index=False).encode('utf-8')

                st.download_button(
                    label="📥 Download Results CSV",
                    data=csv,
                    file_name="sql_analysis_results.csv",
                    mime="text/csv"
                )

# ---------------- WELCOME ---------------- #
else:

    st.markdown("""
    <div class="welcome-box">
        <h1>📂 Upload a CSV File</h1>
        <br>
        <h3>
        Analyze datasets using AI-generated SQL queries,
        smart insights, and interactive visualizations 🚀
        </h3>
    </div>
    """, unsafe_allow_html=True)