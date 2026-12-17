# 🤖 Natural Language to SQL Generator

An AI-powered SQL analytics platform that converts natural language questions into SQL queries, executes them on a MySQL database, and presents results through interactive tables and visualizations.

## 📌 Problem Statement

Working with databases often requires knowledge of SQL. Users without SQL experience may find it difficult to retrieve, analyze, and understand data.

## 💡 Solution

The Natural Language to SQL Generator simplifies database interaction using Generative AI.

Users can enter questions in plain English, and the application uses Google's Gemini API to generate SQL queries dynamically based on the database schema. The generated queries are validated, executed against MySQL, and displayed with explanations, downloadable results, and interactive charts.

## ✨ Key Features

- **Natural Language to SQL:** Convert English questions into MySQL queries using Gemini AI.
- **Dynamic Schema Detection:** Automatically retrieves database tables, columns, and relationships.
- **SQL Validation:** Uses SQLGlot to validate generated queries and restrict execution to SELECT statements.
- **Query Execution:** Executes validated queries on a MySQL database.
- **AI SQL Explanation:** Provides beginner-friendly explanations of generated SQL queries.
- **Interactive Dashboard:** Displays project statistics and analytics.
- **Data Visualization:** Supports Bar, Line, Pie, and Scatter charts using Plotly.
- **CSV Export:** Download query results as CSV files.
- **Query History:** Stores previous queries using SQLite.
- **Smart Query Suggestions:** Provides sample questions to help users explore the database.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | Natural language processing and SQL generation |
| MySQL | Main relational database |
| Streamlit | Web application interface |
| Pandas | Data processing and analysis |
| Plotly | Interactive data visualization |
| SQLGlot | SQL parsing and validation |
| SQLite | Persistent query history |
| python-dotenv | Environment variable management |

## 🏗️ Project Architecture

```text
User
  |
  v
Streamlit Application
  |
  v
Natural Language Question
  |
  v
Gemini AI
  |
  v
Generated SQL Query
  |
  v
SQL Validation (SQLGlot)
  |
  v
MySQL Database
  |
  v
Query Results
  |
  +-------------------+
  |                   |
  v                   v
SQL Explanation   Data Visualization
  |                   |
  +---------+---------+
            |
            v
       CSV Download
```

## 📂 Project Structure

```text
Natural-Language-to-SQL-Generator/
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── notebooks/
│   └── data_cleaning.ipynb
│
├── src/
│   ├── db_connection.py
│   ├── generate_data.py
│   ├── main.py
│   ├── schema.py
│   ├── sql_executor.py
│   ├── sql_generator.py
│   └── test_gemini.py
│
├── app.py
├── requirements.txt
├── workflow.md
├── .gitignore
└── README.md
```

## 📊 Dataset

The project uses an e-commerce dataset containing four related tables:

| Table | Description | Records |
|---|---|---:|
| Customers | Customer information | 50 |
| Products | Product details | 10 |
| Orders | Customer order information | 200 |
| Payments | Payment details | 200 |
| **Total** | | **460** |

### Database Relationships

- Customers → Orders
- Products → Orders
- Orders → Payments

## 🔍 Exploratory Data Analysis Findings

The initial exploratory data analysis produced the following findings:

- **Top Category:** Electronics
- **Top Product:** Shoes
- **Top City by Revenue:** Noida

Shoes were identified as both the most frequently ordered product and the highest revenue-generating product in the analyzed dataset.

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AnushkaChauhan-28/Natural-Language-to-SQL-Generator.git
```

### 2. Navigate to the Project Directory

```bash
cd Natural-Language-to-SQL-Generator
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your own configuration:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=nl_sql_generator

GEMINI_API_KEY=your_gemini_api_key
```

Do not upload your `.env` file or share your API keys and database passwords publicly.

### 6. Set Up MySQL

Create the MySQL database named:

```sql
CREATE DATABASE nl_sql_generator;
```

Create and populate the required tables using the project datasets before running the application.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 💬 Example Natural Language Questions

Try asking:

1. Which city has the highest revenue?
2. Show the total number of customers in each city.
3. Which product category has the highest number of orders?
4. What is the total revenue generated by each payment method?
5. Show the top 5 customers who have spent the most money.
6. Show the total revenue generated in each month.

## 🔐 Security

- Generated SQL is parsed and validated before execution.
- Only SELECT queries are permitted by the application.
- Multiple SQL statements are rejected.
- A read-only MySQL account is used for database access.
- Sensitive configuration values are stored in environment variables.


## 🖥️ Application Screenshots

### 1. Dashboard
![Dashboard](screenshots/dashboard.png)

### 2. SQL Generator – Screenshot 1
![SQL Generator 1](screenshots/sql_generator_1.png)

### 3. SQL Generator – Screenshot 2
![SQL Generator 2](screenshots/sql_generator_2.png)

### 4. SQL Generator – Screenshot 3
![SQL Generator 3](screenshots/sql_generator_3.png)

## 🔮 Future Improvements

- Support for multiple database systems.
- Advanced query optimization.
- More detailed AI-generated analytical insights.
- User authentication and role-based access.
- Improved conversational query capabilities.

## 👩‍💻 Author

**Anushka Chauhan**

B.Tech – CSE(Data Science)

GitHub: [AnushkaChauhan-28](https://github.com/AnushkaChauhan-28)

---

⭐ If you find this project interesting, consider giving the repository a star!