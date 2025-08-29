import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Alankrita@11",
    database="contracts"
)
cursor = conn.cursor()

new_wfState = "Draft"
record_id = 54122

sql = """
UPDATE contracts_data
SET wfstate = %s
WHERE ID = %s
"""

cursor.execute(sql, (new_wfState, record_id))

conn.commit()

print(f"Record with ID {record_id} updated successfully!")

cursor.close()
conn.close()
