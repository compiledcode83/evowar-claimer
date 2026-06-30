import time
import urllib.request
import urllib.parse
import urllib.error
from datetime import datetime

ENDPOINTS = [
    "https://master.evo.pixelhorns.com/api/client/user/collectibles/claim/pack/1",
    "https://master.evo.pixelhorns.com/api/client/user/collectibles/claim/pack/3",
]

BODY = urllib.parse.urlencode({"uuid": "4f4b88c5ee5444158e78f875da9c6a43"}).encode()
INTERVAL = 5 * 60 + 5  # 5 minutes 5 seconds


def claim(url: str) -> None:
    req = urllib.request.Request(
        url,
        data=BODY,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = resp.read().decode()
            print(f"  [{resp.status}] {url.split('/')[-1]} -> {body[:120]}")
    except urllib.error.HTTPError as e:
        print(f"  [HTTP {e.code}] {url.split('/')[-1]} -> {e.read().decode()[:120]}")
    except Exception as e:
        print(f"  [ERR] {url.split('/')[-1]} -> {e}")


def main() -> None:
    print(f"Claimer started. Interval: {INTERVAL}s ({INTERVAL // 60}m {INTERVAL % 60}s)")
    run = 0
    while True:
        run += 1
        print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Run #{run}")
        for url in ENDPOINTS:
            claim(url)
        print(f"  Sleeping {INTERVAL}s...")
        time.sleep(INTERVAL)


if __name__ == "__main__":
    main()
