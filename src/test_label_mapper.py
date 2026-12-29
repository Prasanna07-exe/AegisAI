
from preprocessing.label_mapper import map_label


test_labels = [
    "BENIGN",
    "DDoS",
    "DoS Hulk",
    "FTP-Patator",
    "Botnet",
    "Botnet - Attempted",
    "Infiltration - Portscan",
    "Web Attack - XSS - Attempted",
    "Heartbleed"
]

for label in test_labels:
    print(map_label(label))
