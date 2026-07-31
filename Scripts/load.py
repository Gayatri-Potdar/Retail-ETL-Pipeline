import psycopg2
import pandas as pd
from config import DB_CONFIG
def load_data(df):
    connection = psycopg2.connect(**DB_CONFIG)
    cursor = connection.cursor()
    #print("**Connection Created Successfully**")
    cursor.execute("""
    Truncate table retail_sales Restart Identity;
    """)
    count = 0
    try: 
        for index, row in df.iterrows():
            customer_id = None if pd.isna(row["CustomerID"]) else int(row["CustomerID"])
            cursor.execute("""
            Insert Into retail_sales 
            (
            invoice_no,
            stock_code,
            description,
            quantity,
            invoice_date,
            unit_price,
            customer_id,
            country
            )
            values(%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (
        row["InvoiceNo"],
        row["StockCode"],
        row["Description"],
        int(row["Quantity"]),
        row["InvoiceDate"],
        float(row["UnitPrice"]),
        customer_id,         
        row["Country"]
        ))
        count += 1
    except Exception as e:
        print("="*60)
        print("Error at DataFrame row:", index)
        print(row)
        print("Exception:", e)
        print("="*60)
        raise
    print("\n** Successfully inserted rows : ",count)
    connection.commit()
    cursor.close()
    connection.close()