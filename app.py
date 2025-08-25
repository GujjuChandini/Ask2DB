### streamlit app
from dotenv import load_dotenv
import streamlit as st
import os
import sqlite3
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Define Prompt
prompt = [
    """
    You are an expert AI assistant specializing in converting natural language questions into SQL queries.

    The SQL database is named STUDENT and contains the following columns:
    - NAME (VARCHAR)
    - CLASS (VARCHAR)
    - SECTION (VARCHAR)
    - MARKS (INT)

    Follow these guidelines when generating SQL queries:
    1. Ensure the output contains only the SQL query—do not include explanations, formatting marks, or extra text.
    2. Use proper SQL syntax while maintaining accuracy and efficiency.
    3. If the query involves filtering, apply appropriate WHERE clauses.
    4. If an aggregation is required (e.g., counting records, averaging values), use functions like COUNT, SUM, AVG, MAX, MIN.
    5. Always match column names exactly as provided above.

    #### Examples

    Q: Get all student names and marks.
    A: SELECT NAME, MARKS FROM STUDENT;

    Q: Find students in class '10' with marks greater than 80.
    A: SELECT * FROM STUDENT WHERE CLASS='10' AND MARKS > 80;

    Q: Show the average marks of each section.
    A: SELECT SECTION, AVG(MARKS) FROM STUDENT GROUP BY SECTION;
    """
]

# Function to load Google model and provide SQL query as a response
def get_gemini_response(question, prompt):
    model = genai.GenerativeModel('models/gemini-1.5-flash')
    response = model.generate_content([prompt[0], question])
    return response.text.strip()

# Function to execute SQL query
def read_sql_query(sql, db):
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    col_names = [description[0] for description in cur.description]
    conn.commit()
    conn.close()
    return rows, col_names

# Streamlit App
st.title("🧑‍🎓 Natural Language to SQL - Student DB")

# Input box for user question
question = st.text_input("Ask your question (e.g., 'Show students with marks > 70'):")

if st.button("Get Answer"):
    if question:
        try:
            # Get SQL query from Gemini
            sql_query = get_gemini_response(question, prompt)
            st.subheader("🔹 Generated SQL Query")
            st.code(sql_query, language="sql")

            # Execute query
            rows, cols = read_sql_query(sql_query, "student.db")  # <-- make sure your DB file is named student.db
            st.subheader("📊 Query Result")
            st.dataframe(rows, use_container_width=True, hide_index=True, column_config={c: st.column_config.Column(c) for c in cols})
            
        except Exception as e:
            st.error(f"⚠️ Error: {e}")
    else:
        st.warning("Please enter a question.")
