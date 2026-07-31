import pandas as pd

def transform_data(df):
    print("=" * 50)
    print("transformation report")
    print("=" * 50)
    print("**Remove Duplicate Rows**\n")
    print("Rows before drop:",df.shape[0])
    df = df.drop_duplicates()
    print("Rows after drop:",df.shape[0])
    print("-" * 50)
    print("**Removing Missing Description**\n")
    df = df.dropna(subset=["Description"])
    print("-" * 50)
    print("** Cancel Invoice removeing**\n")
    print(f"Rows Before Removing Cancelled Orders : {df.shape[0]}")
    df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]
    print(f"Rows After Removing Cancelled Orders  : {df.shape[0]}")
    print("-" * 50)
    print("**Remove Invalid Quntity**\n")
    print(f"Rows Before Removing Invalid Quantity : {df.shape[0]}")
    df = df[df["Quantity"] > 0]
    print(f"Rows After Removing Invalid Quantity  : {df.shape[0]}")
    print("-" * 50)
    print("**Remove Invalid Price**\n")
    print(f"Rows Before Removing Invalid Price : {df.shape[0]}")
    df = df[df["UnitPrice"] > 0]
    print(f"Rows After Removing Invalid Price  : {df.shape[0]}")
    print("-" * 50)
    print(" ")
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"]) 
    print(df.dtypes)
    df = df.reset_index(drop=True)
    
    return df
