import requests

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


get_active_bsa_contract_ids()
