#Ask2DB

Ask2DB is an intelligent system that allows users to interact with databases using natural language queries. Instead of writing SQL manually, users can type their questions in plain English, and the system translates them into SQL queries, executes them, and returns results.

🚀 Features

Convert natural language queries into SQL

Support for multiple databases (MySQL, PostgreSQL, SQLite, etc.)

Interactive interface for querying

Agentic AI-based reasoning for complex queries

Lightweight and easy to integrate

🛠️ Tech Stack

Python (Backend)

LangChain / LLMs (for query translation)

Streamlit / Flask (Frontend - optional)

SQLAlchemy (Database ORM)

📂 Project Structure
Ask2DB/
│-- app.py              # Main application entry point
│-- requirements.txt    # Python dependencies
│-- README.md           # Project documentation
│-- venv/               # Virtual environment (ignored in git)
│-- modules/            # Core logic modules

⚙️ Installation

Clone the repository

git clone https://github.com/GujjuChandini/Ask2DB.git
cd Ask2DB


Create and activate a virtual environment

python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate  # On Linux/Mac


Install dependencies

pip install -r requirements.txt


Run the application

python app.py

💡 Example Queries

"Show me all customers who registered in the last 7 days."

"What is the average salary of employees in the Sales department?"

"List the top 5 most sold products."

📌 Roadmap

 Support more databases

 Add authentication & security

 Build a Streamlit/React frontend

 Enable voice-based querying
