import requests

def get_ip_country(ip):
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}", timeout=2)
        data = response.json()
        return data.get("country", "Bilinmiyor")
    except:
        return "Hata"
