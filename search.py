import requests
agiloft_id = '54231'
url = f"https://asiapacificbreweriestest.agiloft.com/ewws/EWSearch?$KB=Asia Pacific Breweries Test&$table=contract&$login=Admin1&$password=Integration@2025&$lang=en&query=id%3D{agiloft_id}&field=contract_number"
payload = {}
header = {}

try:
    responce = requests.request("Get",url, headers=header, data=payload)
    if responce.status_code == 200: 
        data = responce.text
        print(data)
    else:
        print(responce)
except requests.exceptions.RequestException as e:
    print(e)