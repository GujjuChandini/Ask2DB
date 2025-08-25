# Ask2DB

Ask2DB is an **Agentic AI project** that allows users to interact with databases using **natural language queries**.  
Instead of writing complex SQL queries, users can simply ask questions in plain English, and the system will automatically generate and execute the corresponding SQL query to fetch results.

---

## 🚀 Features
- 🗣️ **Natural Language to SQL** – Convert user queries into SQL commands.
- 📊 **Database Connectivity** – Connect to relational databases (e.g., MySQL, PostgreSQL, SQLite).
- 🤖 **Agentic AI** – Uses LLMs (Large Language Models) to understand intent.
- 🌐 **Streamlit UI** – Simple and interactive web interface.
- 🔒 **Error Handling** – Detects invalid queries and provides explanations.

---

## 🛠️ Tech Stack
- **Python 3.10+**
- **LangChain / LLMs**
- **Streamlit** (for UI)
- **SQLAlchemy** (for database connectivity)
- **OpenAI / HuggingFace Models**

---

## 📂 Project Structure
Ask2DB/
│── venv/ # Virtual environment (not pushed to GitHub)
│── app.py # Main Streamlit app
│── requirements.txt # Python dependencies
│── README.md # Project documentation
│── .gitignore # Ignored files (e.g., venv, cache)



---

## ⚙️ Installation & Setup

1️⃣ Clone the repository:
```bash
git clone https://github.com/GujjuChandini/Ask2DB.git
cd Ask2DB
2️⃣ Create and activate a virtual environment:
python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate   # On Mac/Linux
3️⃣ Install dependencies:
pip install -r requirements.txt
4️⃣ Run the Streamlit app:
streamlit run app.py
🎯 Usage
Start the Streamlit app.

Enter your natural language question (e.g., "Show me all employees who joined after 2022").
The app will generate and run the SQL query automatically.
Results will be displayed in a table.

📝 Example Query
Input:
Show me the total sales in January

Generated SQL:
sql
SELECT SUM(amount) FROM sales WHERE MONTH(date) = 1;
Output:
Total Sales = 25000

🤝 Contributing
Contributions are welcome!
Fork the repo
Create a new branch
Make your changes
Submit a Pull Request
