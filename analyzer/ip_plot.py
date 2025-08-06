import matplotlib.pyplot as plt
from collections import Counter

def plot_ip_frequencies(log_entries):
    ip_counts = Counter(entry['ip'] for entry in log_entries)
    common = ip_counts.most_common(10)
    ips = [ip for ip, count in common]
    counts = [count for ip, count in common]

    plt.figure(figsize=(10, 5))
    plt.bar(ips, counts, color="skyblue")
    plt.xticks(rotation=45)
    plt.title("En Çok İstek Yapan IP'ler")
    plt.xlabel("IP Adresi")
    plt.ylabel("İstek Sayısı")
    plt.tight_layout()
    plt.savefig("ip_frekans.png")
    print("Grafik oluşturuldu: ip_frekans.png")
