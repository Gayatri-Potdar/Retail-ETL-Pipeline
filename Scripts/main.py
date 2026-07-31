from extract import extract_data
from transform import transform_data
from load import load_data
file_path = "D:/Retail_ETL_Project/Data/Raw/Online Retail.csv"

#step 1 : Extract
df = extract_data(file_path)

#step 2 : Transform
clean_df = transform_data(df)

print(clean_df.dtypes)
#step 3:
load_data(clean_df)
#print(clean_df.head())
print("=" * 60)
print("ETL Pipeline Completed Successfully")
print("=" * 60)