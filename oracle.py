import requests
from requests.auth import HTTPBasicAuth

base_url = "https://fa-euth-dev90-saasfademo1.ds-fa.oraclepdemos.com"
resource_path = "/fscmRestApi/resources/latest/invoices"
url = base_url + resource_path

username = "Glen.Riley"
password = "BE1=x3cr"

try:
    response = requests.get(url, auth=HTTPBasicAuth(username, password))
    response.raise_for_status()  # Raises an error for HTTP error responses.
    
    data = response.json()
    print("Query results:")
    print(data)
    
except requests.exceptions.HTTPError as http_err:
    print(f"HTTP error occurred: {http_err}")
    print("Response content:", response.text)
except Exception as err:
    print(f"Other error occurred: {err}")
