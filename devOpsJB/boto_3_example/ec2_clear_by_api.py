import requests

def cleanup_moto():
    url = "http://localhost:5000/moto-api/reset"

    response = requests.post(url, timeout=10)
    response.raise_for_status()

    print("All Moto resources deleted successfully!")



cleanup_moto()