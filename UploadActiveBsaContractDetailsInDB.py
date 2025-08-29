import json
import requests
import pandas as pd
import mysql.connector
import numpy as np

def get_active_bsa_contract_ids():
    url = "https://asiapacificbreweriestest.agiloft.com/ewws/EWSearch"
    
    params = {
        "$KB": "Asia Pacific Breweries Test",
        "$table": "contract",
        "$login": "Admin1",
        "$password": "Integration@2025",
        "$lang": "en",
        "search": "Active BSA Contracts",
        "field": "id"  
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        try:
            data = response.json()
            if "result" in data:
                contract_ids = [item["id"] for item in data["result"]]
                print(f"Retrieved {len(contract_ids)} Active BSA Contract IDs")
                return contract_ids
            else:
                print("No result field in response. Response:", data)
        except Exception as e:
            print("Error parsing response:", e)
            print("Raw response:", response.text)
    else:
        print(f"Failed request. Status: {response.status_code}")
        print(response.text)
    return []



def get_contract_details(contract_id):
    url = "https://asiapacificbreweriestest.agiloft.com/ewws/EWSearch"
    
    params = {
        "$KB": "Asia Pacific Breweries Test",
        "$table": "contract",
        "$login": "Admin1",
        "$password": "Integration@2025",
        "$lang": "en",
        "search": f"ID={contract_id}",   
        "field": "ID,wfstate,record_type,contract_type,contract_start_date,contract_end_date,contract_term_in_months,addendum_effective_date,new_sub_category"
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        data = response.json()
        if "result" in data and len(data["result"]) > 0:
            print("Full contract details for", contract_id, ":", data["result"][0])
            with open(f"contract_{contract_id}.json", "w", encoding="utf-8") as f:
                 json.dump(data, f, indent=4)
            print(f"Saved contract details for {contract_id} to file.")


            print("Contract JSON keys:", data["result"][0].keys()) 
            return data["result"][0]  
        else:
            print("No result found for contract", contract_id, "Response:", data)
    else:
        print(f"Failed to fetch details for {contract_id}")
    return None


def clean_contract_data(api_data):
    df = pd.DataFrame([api_data])

    df = df.replace({np.nan: None})
    df = df.where(pd.notnull(df), None)

    date_cols = ["contract_start_date", "contract_end_date", "addendum_effective_date"]
    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce").dt.date

    return df


def insert_contract_to_db(contract_data):
    df = clean_contract_data(contract_data)
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Alankrita@11",  
        database="contracts"
    )
    cursor = conn.cursor()

    for _, row in df.iterrows():
        sql = """
        INSERT IGNORE INTO data_contracts (
            ID, wfstate, record_type, contract_type,
            contract_start_date, contract_end_date,
            contract_term_in_months, addendum_effective_date, new_sub_category
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            wfstate = VALUES(wfstate),
            record_type = VALUES(record_type),
            contract_type = VALUES(contract_type),
            contract_start_date = VALUES(contract_start_date),
            contract_end_date = VALUES(contract_end_date),
            contract_term_in_months = VALUES(contract_term_in_months),
            addendum_effective_date = VALUES(addendum_effective_date),
            new_sub_category = VALUES(new_sub_category)
        """
        cursor.execute(sql, row.tolist())
        print("Row inserted:", row.to_dict())

    conn.commit()
    cursor.close()
    conn.close()
    print(f"Inserted/Updated contract {contract_data.get('ID')} in DB")


if __name__ == "__main__":
    active_bsa_ids = get_active_bsa_contract_ids()
    if active_bsa_ids:
        for cid in active_bsa_ids:
            details = get_contract_details(cid)
            if details:
                insert_contract_to_db(details)

    print("All Active BSA contracts processed successfully!")
    