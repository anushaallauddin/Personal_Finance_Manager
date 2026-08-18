# Personal Finance Manager + Insights 💰

A Python-based Personal Finance Manager that helps users record, manage, search, and analyze their income and expenses.

The application uses CSV file handling to store financial transactions and provides useful financial insights such as spending by category, monthly reports, yearly reports, current balance, and savings rate.

---

## 📌 Project Overview

The Personal Finance Manager is a command-line application developed using Python.

It allows users to:

- Add income and expense transactions
- View all financial transactions
- Calculate total income
- Calculate total expenses
- Check current balance
- Search transactions by category
- Analyze expenses by category
- Generate financial insights
- Search transactions by type
- Generate monthly reports
- Generate yearly reports
- Delete incorrect transactions
- Store transaction data in a CSV file
- Handle invalid user inputs

---

## 🚀 Features

### 1. Add Transaction

Users can record:

- Transaction date
- Category
- Description
- Amount
- Transaction type

Transaction types include:

- Income
- Expense

The application also validates the entered amount and date.

---

### 2. View Transactions

Displays all transactions stored in the CSV file.

Each transaction contains:

- Transaction ID
- Date
- Category
- Description
- Amount
- Transaction Type

---

### 3. Total Income

Calculates the total amount of all income transactions.

---

### 4. Total Expenses

Calculates the total amount spent on expense transactions.

---

### 5. Current Balance

The current balance is calculated as:

**Balance = Total Income - Total Expenses**

---

### 6. Search by Category

Users can search transactions using categories such as:

- Food
- Rent
- Shopping
- Transport
- Education
- Bills

The application displays matching transactions.

---

### 7. Category-wise Expense Analysis

The application calculates total expenses for each category.

Categories are automatically sorted from the highest spending category to the lowest spending category.

Example:

```text
========== EXPENSE BY CATEGORY ==========

Rent                 : 50000.00
Food                 : 25000.00
Shopping             : 15000.00
Transport            : 10000.00

8. Financial Insights

The application provides useful financial insights including:

Total income
Total expenses
Current balance
Highest spending category
Amount spent in the highest spending category
Savings rate

It also provides a simple financial status based on the current balance.

9. Search by Type

Users can search transactions by:

Income
Expense
10. Monthly Report

Users can enter a month in:

YYYY-MM

format.

The application generates:

Monthly income
Monthly expenses
Monthly balance

Example:

========== MONTHLY REPORT ==========


Month            : 2026-05
Total Income     : 150000.00
Total Expenses   : 95000.00
Monthly Balance  : 55000.00
11. Yearly Report

Users can enter a year in:

YYYY

format.

The application generates:

Yearly income
Yearly expenses
Yearly balance
12. Delete Transaction

Users can delete an incorrect transaction by entering its Transaction ID.

The CSV file is automatically updated after deletion.

🛠 Technologies Used
Python
Object-Oriented Programming
CSV File Handling
Exception Handling
Data Analysis
Command-Line Interface
📂 Project Structure
Personal_Finance_Manager/
│
├── main.py
├── finance.py
├── transactions.csv
└── README.md
main.py

Contains the main menu and user interaction logic.

finance.py

Contains the Transaction and FinanceManager classes and handles transaction management and CSV operations.

transactions.csv

Stores the financial transaction data.

README.md

Contains project documentation and instructions.

▶️ How to Run
1. Clone or Download the Project

Download or clone this repository to your computer.

2. Open the Project

Open the project folder in VS Code.

3. Open Terminal

Open the VS Code terminal.

4. Run the Application

Use:

python main.py
5. Select an Option

The application will display a menu:

========== PERSONAL FINANCE MANAGER ==========


1. Add Transaction
2. View Transactions
3. Show Total Income
4. Show Total Expenses
5. Show Current Balance
6. Search by Category
7. Category-wise Expense Analysis
8. Financial Insights
9. Search by Type
10. Monthly Report
11. Yearly Report
12. Delete Transaction
13. Exit
🧪 Input Validation

The application includes exception handling and input validation.

It prevents invalid:

Dates
Amounts
Transaction types
Transaction IDs
Empty categories
Empty descriptions

For example, dates must follow:

YYYY-MM-DD

and transaction amounts must be greater than zero.

📊 Data Management

Transaction data is stored in a CSV file.

The application can:

Read existing transactions
Add new transactions
Update the CSV file
Delete transactions
Analyze stored financial data

This demonstrates practical file handling and CRUD operations.

💡 Example Operations

A user can:

Add a salary transaction as income.
Add food, rent, transport, or shopping expenses.
View all transactions.
Check total income and expenses.
Calculate the current balance.
Identify the highest spending category.
Review monthly financial performance.
Review yearly financial performance.
Delete incorrect transactions.
🎯 Project Objectives

The main objectives of this project are to:

Practice Python programming
Apply Object-Oriented Programming concepts
Work with CSV datasets
Perform basic financial data analysis
Implement CRUD operations
Apply exception handling
Build a practical command-line application
Generate meaningful financial insights
📚 Skills Demonstrated
Python Programming
Object-Oriented Programming
File Handling
CSV Data Management
Data Analysis
Exception Handling
CRUD Operations
Problem Solving
Data Validation
Financial Analysis
🔮 Future Improvements

The project can be further enhanced by adding:

Interactive charts and graphs
Power BI dashboard integration
Budget planning
Budget alerts
Expense prediction
Automated financial recommendations
SQLite or MySQL database
Web-based interface
User authentication
Export reports to Excel or PDF
👩‍💻 Author

Anusha Allauddin

Aspiring Data Analyst | Python | SQL | Excel | Power BI

⭐ Project Highlights

This project demonstrates how Python can be used to transform raw financial transaction data into useful information and actionable financial insights.

It combines transaction management, data analysis, validation, file handling, and financial reporting into one practical application.



