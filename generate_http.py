from faker import Faker
import httpx
import time

API_URL = "https://api-origin.ankushkalra.com/notes"
DELAY_SECONDS = 2.0
TOTAL_REQUESTS = 1  # Set to None to loop indefinitely
HEADERS = {
    "Content-Type": "application/json"
}

fake = Faker()

def main() -> None:
    count = 0
    with httpx.Client(headers=HEADERS, timeout=10.0) as client:
        while TOTAL_REQUESTS is None or count < TOTAL_REQUESTS:
            payload = {
                "content": fake.sentence(nb_words=4)
            }
            try:
                response = client.post(API_URL, json=payload)
                response.raise_for_status()
                print(f"[{count}] {response.status_code} -> {response.text[:120]}")
            except httpx.HTTPStatusError as exc:
                print(
                        f"[{count}] HTTP {exc.response.status_code}: "
                        f"{exc.response.text[:120]}"
                    )
            except httpx.RequestError as exc:
                print(f"[{count}] Request failed: {exc}")

            if TOTAL_REQUESTS is None or count < TOTAL_REQUESTS:
                time.sleep(DELAY_SECONDS)

if __name__ == "__main__":
    main()
