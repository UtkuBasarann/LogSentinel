from collections import Counter

def detect_anomalies(log_entries):
    counter = Counter(entry['ip'] for entry in log_entries)
    anomalies = [ip for ip, count in counter.items() if count > 10]
    return anomalies
