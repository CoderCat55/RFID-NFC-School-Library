import requests
import os
from concurrent.futures import ThreadPoolExecutor
import time
print(os.getcwd())

BASE_URL = "https://caps.b-cdn.net/202/4k-2-lightyear/full/lightyear4k-animationscreencaps.com-{}.jpg"
SAVE_DIR = r"C:\Users\Bemol\Desktop\lightyearCaps"
TOTAL_IMAGES = 11340

os.makedirs(SAVE_DIR, exist_ok=True)
print(os.getcwd())
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Referer": "https://animationscreencaps.com/",
    "Accept": "image/webp,image/apng,image/*,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}

def download_image(n):
    url = BASE_URL.format(n)
    path = os.path.join(SAVE_DIR, f"lightyear-{n:05d}.jpg")
    if os.path.exists(path):
        return
    try:
        r = requests.get(url, headers=HEADERS, timeout=15)
        if r.status_code == 200:
            with open(path, "wb") as f:
                f.write(r.content)
            print(f"✓ {n}")
        elif r.status_code == 404:
            print(f"✗ {n} not found (end of images)")
        else:
            print(f"? {n} status {r.status_code}")
    except Exception as e:
        print(f"Error {n}: {e}")

with ThreadPoolExecutor(max_workers=5) as executor:
    executor.map(download_image, range(1, TOTAL_IMAGES + 1))

print("Done!")