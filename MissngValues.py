import pandas as pd
import requests

BASE_URL   = "https://asiapacificbreweriestest.agiloft.com/ewws/EWSearch"
KB         = "Asia Pacific Breweries Test"
TABLE      = "contract"
LOGIN      = "Admin1"
PASSWORD   = "Integration@2025"
LANG       = "en"

HTTP_METHOD = "GET"

CSV_PATH = "contracts.csv"

FIELD_MAP = {
    "Contract Number":          "contract_number",
    "ID":                       "id",
    "wfstate":                  "wfstate",
    "record_type":              "record_type",
    "contract_type":            "contract_type",
    "contract_start_date":      "contract_start_date",
    "contract_end_date":        "contract_end_date",
    "contract_term_in_months":  "contract_term_in_months",
    "addendum_effective_date":  "addendum_effective_date",
    "new_sub_category":         "new_sub_category",
}

TARGET_COLUMNS = [
    "Contract Number",
    "wfstate",
    "record_type",
    "contract_type",
    "contract_start_date",
    "contract_end_date",
    "contract_term_in_months",
    "addendum_effective_date",
    "new_sub_category",
]

def fetch_field_value(contract_id: str, api_field: str) -> str | None:
    params = {
        "$KB": KB,
        "$table": TABLE,
        "$login": LOGIN,
        "$password": PASSWORD,
        "$lang": LANG,
        "query": f"id={contract_id}",
        "field": api_field,
    }

    try:
        if HTTP_METHOD.upper() == "GET":
            r = requests.get(BASE_URL, params=params, timeout=30)
        else:
            r = requests.post(BASE_URL, data=params, timeout=30)

        if r.status_code == 200:
            val = (r.text or "").strip()
            if val in ("", "None", "null", "NULL"):
                return None
            return val
        else:
            print(f"[API {api_field} for ID {contract_id}] HTTP {r.status_code}: {r.text[:200]}")
            return None
    except requests.RequestException as e:
        print(f"[API error for ID {contract_id}, field {api_field}] {e}")
        return None

def normalize_id(raw_id) -> str:
    if pd.isna(raw_id):
        return ""
    try:
        return str(int(float(raw_id)))
    except Exception:
        return str(raw_id).strip()

def is_blank(val) -> bool:
    return (pd.isna(val)) or (str(val).strip() == "")

def main():
    df = pd.read_csv(CSV_PATH, dtype=str)

    # Outer loop: IDs
    for idx, row in df.iterrows():
        contract_id = normalize_id(row.get("ID", ""))
        if not contract_id:
            print(f"[Row {idx}] Missing ID in CSV, skipping row.")
            continue

        # Inner loop: fields
        for csv_field in TARGET_COLUMNS:
            if csv_field not in df.columns:
                continue

            local_val = row[csv_field] if csv_field in row else ""

            if is_blank(local_val):  # if missing
                api_field = FIELD_MAP.get(csv_field)
                if not api_field:
                    continue

                fetched = fetch_field_value(contract_id, api_field)

               
                if fetched is not None:
                    df.at[idx, csv_field] = fetched

    out_path = "MissingValues.csv"
    df.to_csv(out_path, index=False)
    print(f"\n✅ Completed. File saved: {out_path}")

if __name__ == "__main__":
    main()
