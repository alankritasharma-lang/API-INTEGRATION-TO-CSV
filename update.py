import requests

record_id = '595'
url = f"https://virtuos-digital-ltd171270.saas.agiloft.com/ewws/EWUpdate?$KB=Darwinbox Demo&$table=contract&$login=admin&$password=Batra@123456&$lang=en&id={record_id}&record_type=Child Contract"

try:
    response = requests.get(url)
    if response.status_code == 200:
        print("Contract Type:", response.text)
    else:
        print("Error:", response.status_code, response.text)
except requests.exceptions.RequestException as e:
    print("Request failed:", e)

