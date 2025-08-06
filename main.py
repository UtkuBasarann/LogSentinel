from analyzer.parser import parse_log
from analyzer.anomaly_detector import detect_anomalies
from analyzer.geoip_lookup import get_ip_country
from analyzer.geoip_map import plot_ips_on_map
from analyzer.email_alert import send_email_alert
from analyzer.ip_plot import plot_ip_frequencies

log_path = input("Log dosyası yolunu girin (örnek: logsample/apache.log): ")
entries = parse_log(log_path)
anomalies = detect_anomalies(entries)

print("Şüpheli girişler (IP - Ülke):")
for ip in anomalies:
    country = get_ip_country(ip)
    print(f"{ip} - {country}")

# Harita oluştur
plot_ips_on_map(anomalies)

# Grafik oluştur
plot_ip_frequencies(entries)

# E-posta gönder
gonder = input("Şüpheli IP listesini e-posta ile göndermek ister misiniz? (e/h): ")
if gonder.lower() == "e":
    sender = input("Gönderici Gmail adresi: ")
    password = input("Gönderici Gmail şifresi: ")
    recipient = input("Alıcı e-posta adresi: ")
    send_email_alert(anomalies, sender, password, recipient)
