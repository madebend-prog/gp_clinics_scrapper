import requests
import time
import random

headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
}

def fetch(url):
    try:
        time.sleep(random.uniform(1, 3))
        r = requests.get(url, headers=headers, timeout=10)
        r.raise_for_status()
        r.encoding = "utf-8"
        html = r.text
        return html
        
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
        return None