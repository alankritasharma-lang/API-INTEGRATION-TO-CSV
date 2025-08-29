import requests
import pandas as pd

db = pd.read_csv("contracts.csv")
ids = db['ID'].tolist()
print(ids)

columns = [
    "ID","wfstate","record_type","contract_type",
    "contract_start_date","contract_end_date",
    "contract_term_in_months","addendum_effective_date","new_sub_category"
]

results = []

for i in ids:
    url = f"https://asiapacificbreweriestest.agiloft.com/ewws/EWSearch?$KB=Asia Pacific Breweries Test&$table=contract&$login=Admin1&$password=Integration@2025&$lang=en&query=id={i}&field=wfstate&field=record_type&field=contract_type&field=contract_start_date&field=contract_end_date&field=contract_term_in_months&field=addendum_effective_date&field=new_sub_category"
    response = requests.get(url)
    
    field_dict = {}
    for part in response.text.replace("\r","").replace("\n","").split(";"):
        if "=" in part:
            key, val = part.split("=", 1)
            field_dict[key.strip()] = val.strip().strip("'")

    row = [i]
    for col in columns[1:]:
        matched_val = ""
        for k, v in field_dict.items():
            if col in k:  
                matched_val = v
                break
        row.append(matched_val)
    
    results.append(row)

output_df = pd.DataFrame(results, columns=columns)
output_df.to_csv("contracts_updated.csv", index=False)

print("contracts_updated.csv created successfully")
