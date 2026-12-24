import requests

API_URL = "https://jsonplaceholder.typicode.com/users"


def extract_users(url=API_URL, timeout=10):
    """Canlı REST API'den kullanıcı verilerini JSON olarak çeker."""
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()  # 4xx / 5xx hatalarında exception fırlatır
    return response.json()


if __name__ == "__main__":
    raw_users = extract_users()
    print(f"API'den {len(raw_users)} kullanıcı çekildi.")
    print("İlk kayıt örneği:", raw_users[0])