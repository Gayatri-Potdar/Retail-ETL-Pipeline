# Retail ETL Pipeline using Python & PostgreSQL

## 📌 Project Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline built using Python, Pandas, and PostgreSQL. The pipeline extracts raw retail transaction data from a CSV file, performs data cleaning and transformation, and loads the processed data into a PostgreSQL database for further analysis.

---

## 🎯 Objective

The main objective of this project is to understand and implement the ETL process used in Data Engineering by:

- Extracting raw retail sales data
- Cleaning and transforming the data
- Loading the processed data into PostgreSQL
- Preparing data for analysis and reporting

---

## 🛠️ Technologies Used

- Python 3.13
- Pandas
- PostgreSQL
- psycopg2
- openpyxl
- VS Code

---

## 📁 Project Structure

```
Retail_ETL_Project/
│
├── Data/
│   ├── Raw/
│   └── Processed/
│
├── Scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── main.py
│   └── config.py
│
|
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ ETL Workflow

### Extract
- Read the retail sales dataset from a CSV file.
- Perform initial data profiling.

### Transform
- Remove duplicate records.
- Remove rows with missing descriptions.
- Remove cancelled invoices.
- Remove invalid quantities and prices.
- Convert `InvoiceDate` to datetime format.
- Reset the DataFrame index.

### Load
- Connect to PostgreSQL.
- Clear the destination table using `TRUNCATE`.
- Load the cleaned data into the `retail_sales` table.
- Commit the transaction and close the database connection.

---

## ▶️ How to Run

1. Clone the repository.
2. Install the required packages.

```bash
pip install -r requirements.txt
```

3. Create the PostgreSQL database.
4. Update the database credentials in `config.py`.
5. Run:

```bash
python main.py
```

---

## 📊 Features

- Modular ETL architecture
- Data cleaning using Pandas
- PostgreSQL integration
- Automatic table refresh using TRUNCATE
- Clean and maintainable project structure

---

## 🚀 Future Enhancements

- Bulk loading using `execute_values()`
- Logging support
- Exception logging
- Automated table creation
- Power BI dashboard integration

---

## 👩‍💻 Author

**Gayatri Potdar**