import pandas as pd
import mysql.connector
import numpy as np

df = pd.read_csv("contracts_updated.csv")
df = df.replace({np.nan: None})

df = df.where(pd.notnull(df), None)

date_cols = ["contract_start_date", "contract_end_date", "addendum_effective_date"]
for col in date_cols:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], errors="coerce").dt.date


conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Alankrita@11",  
    database="contracts"
)
cursor = conn.cursor()

for _, row in df.iterrows():
    sql = """
    INSERT IGNORE INTO contracts_data (
        ID, wfstate, record_type, contract_type,
        contract_start_date, contract_end_date,
        contract_term_in_months, addendum_effective_date, new_sub_category
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    cursor.execute(sql, row.tolist())

conn.commit()
cursor.close()
conn.close()

print("Data inserted successfully!")
