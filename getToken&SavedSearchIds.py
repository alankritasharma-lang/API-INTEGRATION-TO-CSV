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


token = get_access_token()
print(token)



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


token = get_access_token()
if token:
    filter_ids = get_saved_filter_ids(token)
    print(filter_ids)

