# Bank Fraud Analysis

A study project focused on learning **SQL**, **database creation**, and **financial fraud pattern detection**.

The idea was to simulate a small banking system — generating fake clients and transactions — and then apply SQL queries to identify suspicious behaviors, such as unusually high transactions or recurring patterns that could indicate fraud.

---

## 💾 Project structure

- **create_database.py** → Creates the database and tables (`clients` and `transactions`);
- **insert_data.py** → Generates and inserts fake data using the `Faker` library;
- **queries.py** → Runs SQL queries to:
  - List the top 5 clients with the highest income;
  - Calculate total balance per client;
  - Identify suspicious transactions (values above R$900);
  - Detect possible fraud patterns (3+ transactions above R$800 on the same day).

---

## 🛠️ Technologies and concepts

- **Python (sqlite3, Faker, random)**
- **SQL** (JOIN, GROUP BY, HAVING, aggregation, filtering)
- **SQLite database**
- **Simulated financial data analysis**

---

## 📊 Results

The SQL queries generate reports such as:
- Top 5 clients with the highest income;
- Transaction totals and positive/negative balance status;
- List of suspicious transactions;
- Detection of potential fraud patterns.

The focus was to understand the **logic behind financial anomaly detection** and to practice **data manipulation with SQL**.

---

## 🎯 Learning goals

- Database design and relational modeling  
- Writing and interpreting SQL queries  
- Detecting behavioral patterns in financial data  

---

## 💡 Next steps

- Implement data visualization in Python;  
- Automate alerts for suspicious transactions;  
- Migrate the project to **PostgreSQL** for more advanced analysis.

---

👩‍💻 Developed by **Maria Eduarda Tavares** — part of my continuous learning journey in data, cloud, and AI.
