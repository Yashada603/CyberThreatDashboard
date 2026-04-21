import pandas as pd
import random

def fetch_threat_data():
    threats = ["Malware", "Phishing", "Ransomware", "DDoS", "Botnet"]
    countries = ["USA", "India", "China", "Russia", "Germany"]

    data = []

    for i in range(50):
        data.append({
            "Threat Type": random.choice(threats),
            "Country": random.choice(countries),
            "Severity": random.randint(1, 10)
        })

    df = pd.DataFrame(data)
    return df