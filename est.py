import shodan

api = shodan.Shodan('xKwaudKcDuUyBLGHzrrASa9b5ddXLwwJ')

try:
    info = api.info()
    print("API Key is valid ✅")
    print(f"Plan: {info['plan']}")
    print(f"Scan Credits: {info['scan_credits']}")
    print(f"Query Credits: {info['query_credits']}")
except Exception as e:
    print(f"Error: {e}")
