import requests

url = "https://vdxsahxolderktqlwuzd.supabase.co/rest/v1/test_sales"
headers = {
    "apikey": "sb_publishable_4nAgjZ-ZYrjXvLNHA9bSAw_6id70Zgi",
    "Authorization": "Bearer sb_publishable_4nAgjZ-ZYrjXvLNHA9bSAw_6id70Zgi"
}

response = requests.get(url, headers=headers)

print("Status:", response.status_code)
print("Data:", response.json())