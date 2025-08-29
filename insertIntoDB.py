import requests
import mysql.connector
import pandas as pd

# -------------------- STEP 1: LOGIN --------------------
def login():
    url = "https://asiapacificbreweriestest.agiloft.com/ewws/EWLogin"

    # Use form-data (not JSON) for Agiloft login
    payload = {
        "$KB": "Asia Pacific Breweries Test",
        "$login": "Admin1",
        "$password": "Integration@2025"
    }

    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }

    response = requests.post(url, data=payload, headers=headers)

    if response.status_code == 200:
        try:
            data = response.json()
            if "EWSESSION" in data:
                print("✅ Login successful!")
                return data["EWSESSION"]
            else:
                print("❌ Login response did not contain EWSESSION:", data)
                return None
        except Exception as e:
            print("❌ Error parsing login response:", e, response.text)
            return None
    else:
        print(f"❌ Login failed: {response.status_code} {response.text}")
        return None


# -------------------- STEP 2: FETCH CONTRACT IDS --------------------
def get_active_bsa_contract_ids(session_token):
    url = "https://asiapacificbreweriestest.agiloft.com/ewws/EWSavedSearchRun"

    params = {
        "$KB": "Asia Pacific Breweries Test",
        "$table": "contract",
        "$login": "Admin1",
        "$password": "Integration@2025",
        "$id": "132618",  # Example saved search ID
        "$output": "ids"
    }

    headers = {
        "Cookie": f"EWSESSION={session_token}"
    }

    response = requests.post(url, data=params, headers=headers)

    if response.status_code == 200:
        try:
            ids = response.json().get("ids", [])
            print("✅ Active BSA Contract IDs:", ids)
            return ids
        except Exception as e:
            print("❌ Error parsing contract IDs:", e, response.text)
            return []
    else:
        print(f"❌ Error fetching contract IDs: {response.status_code} {response.text}")
        return []


# -------------------- STEP 3: FETCH CONTRACT DETAILS --------------------
def get_contract_details(session_token, contract_id):
    url = "https://asiapacificbreweriestest.agiloft.com/ewws/EWSimpleSearch"

    params = {
        "$KB": "Asia Pacific Breweries Test",
        "$table": "contract",
        "$id": contract_id
    }

    headers = {
        "Cookie": f"EWSESSION={session_token}"
    }

    response = requests.post(url, data=params, headers=headers)

    if response.status_code == 200:
        try:
            return response.json()
        except Exception as e:
            print("❌ Error parsing contract details:", e, response.text)
            return None
    else:
        print(f"❌ Error fetching contract details for {contract_id}: {response.status_code}")
        return None


# -------------------- STEP 4: SAVE TO MYSQL --------------------
def save_to_mysql(data):
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="your_mysql_password",
            database="contracts_db"
        )
        cursor = conn.cursor()

        insert_query = """
        INSERT INTO contracts_data (
            contract_id, contract_title, contract_type, counterparty,
            start_date, end_date, status
        ) VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(insert_query, (
            data.get("id"),
            data.get("Contract_Title"),
            data.get("Contract_Type"),
            data.get("Counterparty"),
            data.get("Start_Date"),
            data.get("End_Date"),
            data.get("Status")
        ))

        conn.commit()
        print(f"✅ Contract {data.get('id')} inserted successfully!")

    except Exception as e:
        print("❌ MySQL insert error:", e)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


# -------------------- MAIN --------------------
if __name__ == "__main__":
    session_token = login()
    if session_token:
        contract_ids = get_active_bsa_contract_ids(session_token)
        for cid in contract_ids:
            details = get_contract_details(session_token, cid)
            if details:
                save_to_mysql(details)
