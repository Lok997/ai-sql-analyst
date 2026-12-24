# 🤖 AI SQL Analyst

### Transform Natural Language into SQL Queries with Generative AI

\<p align="center">   \<strong>Ask questions in simple English. Generate SQL. Understand your data.\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.10+-blue?logo=python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/Database-MySQL-orange?logo=mysql](https://img.shields.io/badge/Database-MySQL-orange?logo=mysql)" />   \<img src="[https://img.shields.io/badge/AI-Google%20Gemini-4285F4?logo=google](https://img.shields.io/badge/AI-Google%20Gemini-4285F4?logo=google)" />   \<img src="[https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit](https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit)" />   \<img src="[https://img.shields.io/badge/Status-Under%20Development-yellow](https://img.shields.io/badge/Status-Under%20Development-yellow)" /> \</p>

---

## 📌 1. Project Overview

AI SQL Analyst is an AI-powered database assistant that allows users to interact with relational databases using natural language instead of manually writing SQL queries.

The application uses Google's Gemini API to understand user questions, analyze database schema information, and generate relevant SQL queries.

It connects to a MySQL database and incorporates SQL validation to help ensure that generated queries follow the intended database operations.

The goal is to simplify database interaction and make SQL-based data analysis more accessible to developers, students, analysts, and business users.

**Instead of writing SQL manually, users can ask questions in simple English and get AI-assisted SQL queries.**

## 🎯 2. Problem Statement

Working with databases often requires knowledge of SQL, database relationships, joins, filtering, aggregation, and query syntax.

This creates challenges for:

- Beginners who are learning SQL.
- Business users who need data but lack technical SQL knowledge.
- Data analysts who frequently write repetitive queries.
- Developers who want to simplify database interactions.

### 💡 Proposed Solution

AI SQL Analyst addresses this problem by combining Generative AI with MySQL.

It provides:

- Natural language understanding.
- AI-powered SQL query generation.
- Database schema awareness.
- SQL query validation.
- MySQL database connectivity.

The project aims to create a more accessible and intelligent way to interact with structured data.

## ⭐ 3. Project Description – STAR Method

### S – Situation

Working with relational databases requires users to understand SQL syntax, table structures, relationships, and query operations. Users without SQL experience may find it difficult to retrieve meaningful information from databases.

### T – Task

The objective was to develop an AI-powered SQL assistant that could understand natural language questions, identify relevant database information, and generate appropriate SQL queries.

### A – Action

Developed a Python-based application using:

- Google Gemini API for natural language understanding and SQL generation.
- MySQL for relational database management.
- Python for application logic and database integration.
- Database schema context to help generate relevant SQL.
- SQL validation to check generated queries.
- Streamlit as the application interface.

### R – Result

Established the core foundation of an AI-powered SQL assistant with Gemini integration, MySQL connectivity, schema understanding, and SQL validation.

The project is being developed further to support a complete database analysis workflow, including query execution, explanations, visualizations, and business insights.

## 📊 4. Project Description – XYZ Method

**X – Accomplished:** Built the foundation of an AI-powered Natural Language to SQL application.

**Y – Measured by:** Implementation of Gemini-based SQL generation, MySQL connectivity, database schema understanding, and SQL validation.

**Z – By doing:** Integrating Python, Google Gemini API, MySQL, and Streamlit to simplify database interactions using natural language.

**Resume-ready one-line description:**

Developed an AI-powered SQL Analyst using Python, Google Gemini API, and MySQL to convert natural language questions into SQL queries, understand database schemas, and validate generated queries.

## 🛠️ 5. Technology Stack

| Technology        | Application                    |
| ----------------- | ------------------------------ |
| Python            | Core application development   |
| Google Gemini API | AI-powered SQL generation      |
| MySQL             | Relational database            |
| SQL               | Database querying              |
| Streamlit         | Interactive web interface      |
| Pandas            | Data manipulation and analysis |
| Plotly            | Interactive data visualization |
| Git               | Version control                |
| GitHub            | Source code management         |
| VS Code           | Development environment        |

## 🏗️ 6. System Architecture

```text
                 USER
                   |
                   ▼
       Natural Language Question
                   |
                   ▼
          STREAMLIT INTERFACE
                   |
                   ▼
            PYTHON BACKEND
                   |
                   ▼
           GOOGLE GEMINI API
                   |
                   ▼
         DATABASE SCHEMA CONTEXT
                   |
                   ▼
          SQL QUERY GENERATION
                   |
                   ▼
             SQL VALIDATION
                   |
                   ▼
             MYSQL DATABASE
                   |
                   ▼
          QUERY RESULT PROCESSING
                   |
                   ▼
          FUTURE ANALYSIS LAYER
             (Insights / Charts)
```

## 🔄 7. How Does the Project Work?

The application follows these steps:

**Step 1 – User Input**

The user enters a question in natural language.

Example:

"Show me all customers."

**Step 2 – Natural Language Processing**

The application processes the question and prepares the relevant database schema context.

**Step 3 – AI Processing**

Google Gemini API analyzes the question and generates an appropriate SQL query.

**Step 4 – SQL Validation**

The generated query is checked through the SQL validation component.

**Step 5 – Database Integration**

The application uses its MySQL connection to interact with the database.

**Step 6 – Future Result Analysis**

The planned analysis layer will process query results and provide explanations, business insights, and visualizations.

## 🗄️ 8. Database Design

Database Name: `ai_sql_analyst`

The project uses a relational database containing the following tables:

| Table Name  | Purpose                           |
| ----------- | --------------------------------- |
| customers   | Stores customer information       |
| orders      | Stores customer order information |
| order_items | Stores individual order items     |
| products    | Stores product details            |
| payments    | Stores payment information        |

### Database Relationships

- One customer can have multiple orders.
- One order can contain multiple order items.
- One product can appear in multiple order items.
- Orders are associated with payment records.

These relationships provide a foundation for practicing SQL joins, filtering, aggregation, and business-related queries.

## 📂 9. Project Structure

```text
AI-SQL-Analyst/
│
├── app/
│   ├── streamlit_app.py
│   ├── sql_generator.py
│   ├── schema.py
│   ├── sql_validator.py
│   └── database.py
│
├── .env
├── .gitignore
├── requirements.txt
├── test_db.py
└── README.md
```

*Note: This represents the intended logical organization. Keep the actual filenames and folders aligned with the files present in your GitHub repository.*

## ⚙️ 10. Installation & Setup Guide

Follow these steps to run the project on your local machine.

### Prerequisites

Install the following:

- Python 3.10 or above.
- MySQL Server.
- MySQL Workbench (optional).
- Visual Studio Code.
- Google Gemini API key.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Lok997/ai-sql-analyst.git
```

### Step 2: Open Project Directory

```bash
cd ai-sql-analyst
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Configure MySQL Database

Open MySQL Workbench or MySQL Command Line.

Create the database:

```sql
CREATE DATABASE ai_sql_analyst;
```

Create and configure the required tables using the project's database setup scripts or SQL schema.

### Step 7: Configure Environment Variables

Create a `.env` file in the root directory.

```env
GEMINI_API_KEY=your_gemini_api_key

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=ai_sql_analyst
```

Replace the example credentials with your actual local configuration.

**Important:** Never upload your `.env` file or API key to GitHub.

### Step 8: Test MySQL Connection

```bash
python test_db.py
```

Expected output:

```text
MySQL connection successful!
```

### Step 9: Run the Streamlit Application

If your main application file is `app/streamlit_app.py`, execute:

```bash
streamlit run app/streamlit_app.py
```

If your entry point has a different filename, use that actual path.

### Step 10: Access the Application

Streamlit will provide a local URL, normally:

```text
http://localhost:8501
```

Open the URL in your browser.

## 💬 11. Example SQL Use Cases

The following questions demonstrate the type of database operations the application is designed to support.

| User Question                         | SQL Concept     |
| ------------------------------------- | --------------- |
| Show all customers                    | SELECT          |
| Find total customers                  | COUNT           |
| Show products above ₹1,000            | WHERE           |
| Find the five most expensive products | ORDER BY, LIMIT |
| Show customer order details           | JOIN            |
| Calculate total sales                 | SUM             |
| Find average product price            | AVG             |
| Calculate monthly orders              | GROUP BY        |

These are example use cases, not a claim that every query has already been tested in the application.

## 🔐 12. Security Considerations

Database security is an important part of an AI-powered SQL application.

The project considers the following safeguards:

- API keys are stored in environment variables.
- Database credentials are not committed to GitHub.
- Generated SQL should be validated before execution.
- Read-only database permissions are recommended.
- Destructive SQL commands should be restricted.
- User input and generated queries should be handled carefully.

## 🚧 13. Development Roadmap

### Core Foundation

- [x] Python environment setup
- [x] GitHub repository setup
- [x] MySQL database creation
- [x] MySQL connection testing
- [x] Gemini API-based SQL generation
- [x] Database schema understanding
- [x] SQL validation

### Next Development Steps

- [ ] Complete safe SQL execution workflow
- [ ] Display query results in Streamlit
- [ ] Explain SQL queries in simple language
- [ ] Generate AI-powered business insights
- [ ] Add interactive data visualizations
- [ ] Implement query history
- [ ] Add conversational follow-up questions
- [ ] Add SQL optimization suggestions
- [ ] Improve error handling
- [ ] Complete testing and deployment

## 🎓 14. Learning Outcomes

Through this project, I am developing practical experience in:

- Generative AI application development.
- Natural Language Processing concepts.
- Prompt engineering.
- Python backend development.
- MySQL database connectivity.
- SQL query generation and validation.
- Database schema design and relationships.
- API integration.
- Streamlit application development.
- Git and GitHub project management.

## 👨‍💻 15. About the Developer

**Lokesh Chaudhari**

BCA Graduate | MCA Student | Aspiring Data Analyst & AI/ML Engineer

I am interested in developing practical applications using Python, SQL, Data Analytics, Machine Learning, and Generative AI.

This project represents my practical exploration of combining Large Language Models with relational databases to simplify data access and analysis.

### Connect With Me

- GitHub: [https://github.com/Lok997](https://github.com/Lok997)
- LinkedIn: [https://www.linkedin.com/](https://www.linkedin.com/)

## ⭐ 16. Feedback & Contributions

Suggestions, improvements, and contributions are welcome.

If you find this project interesting, consider giving the repository a star ⭐.

---

\<p align="center">
&#x20; \<strong>Built with Python, MySQL & Generative AI.\</strong>
&#x20; \<br>
&#x20; Learning, Building and Improving 🚀
\</p>
