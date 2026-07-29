import requests
import trafilatura

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/138.0 Safari/537.36"
    )
}

def extract(url):
    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=15,
        )

        response.raise_for_status()

        text = trafilatura.extract(response.text)

        return text or ""

    except Exception as e:
        print(f"Couldn't extract {url}")
        print(e)
        return ""