import folium
import requests

def plot_ips_on_map(ip_list, output_file="ip_map.html"):
    ip_map = folium.Map(location=[20, 0], zoom_start=2)
    for ip in ip_list:
        try:
            resp = requests.get(f"http://ip-api.com/json/{ip}", timeout=2)
            data = resp.json()
            if data["status"] == "success":
                lat = data["lat"]
                lon = data["lon"]
                country = data.get("country", "Bilinmiyor")
                folium.Marker([lat, lon], popup=f"{ip} - {country}").add_to(ip_map)
        except:
            continue
    ip_map.save(output_file)
    print(f"Harita oluşturuldu: {output_file}")
