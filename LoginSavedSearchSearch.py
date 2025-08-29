import requests

def get_access_token():
    url = "https://asiapacificbreweriestest.agiloft.com/ewws/EWLogin"
    
    payload = {
        "$KB": "Asia Pacific Breweries Test",
        "$table": "contract",
        "$login": "Admin1",
        "$password": "Integration@2025",
        "$lang": "en"
    }
    
    response = requests.post(url, data=payload)
    
    if response.status_code == 200:
        data = response.json()  
        access_token = data.get("access_token")  
        print("Access token retrieved successfully!")
        return access_token
    else:
        print(f"Failed to get token. Status code: {response.status_code}")
        print(response.text)
        return None


def get_saved_filter_ids(access_token):
    url = "https://asiapacificbreweriestest.agiloft.com/ewws/EWSavedSearch/.json?$KB=Asia Pacific Breweries Test&$table=contract"
    
    headers = {
        "Authorization": f"Bearer {access_token}", 
        "Content-Type": "application/json"
    }
    
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        saved_filter_ids = [item['id'] for item in data.get("result", [])]  
        print("Saved Filter IDs retrieved successfully!")
        return saved_filter_ids
    else:
        print(f"Failed to get saved filters. Status code: {response.status_code}")
        print(response.text)
        return None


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
                print("Active BSA Contract IDs:", contract_ids)
                return contract_ids
            else:
                print("No result field in response. Response:", data)
        except Exception as e:
            print("Error parsing response:", e)
            print("Raw response:", response.text)
    else:
        print(f"Failed request. Status: {response.status_code}")
        print(response.text)


if __name__ == "__main__":
    token = get_access_token()
    if token:
        filter_ids = get_saved_filter_ids(token)
        print("All Saved Filter IDs:", filter_ids)
        active_bsa_ids = get_active_bsa_contract_ids()
        print("Active BSA Contracts:", active_bsa_ids)
