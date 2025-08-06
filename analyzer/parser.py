import re

def parse_log(filepath):
    pattern = re.compile(r'(\d+\.\d+\.\d+\.\d+) - - \[(.*?)\] "(.*?)" (\d{3})')
    entries = []
    with open(filepath, 'r') as file:
        for line in file:
            match = pattern.search(line)
            if match:
                entries.append({
                    "ip": match.group(1),
                    "timestamp": match.group(2),
                    "request": match.group(3),
                    "status": match.group(4)
                })
    return entries
