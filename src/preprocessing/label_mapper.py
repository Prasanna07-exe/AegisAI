
ATTACK_FAMILY_MAP = {
    "BENIGN": "BENIGN",

    "DDoS": "DDoS",

    "DoS GoldenEye": "DoS",
    "DoS Hulk": "DoS",
    "DoS Slowhttptest": "DoS",
    "DoS Slowloris": "DoS",

    "FTP-Patator": "Brute Force",
    "SSH-Patator": "Brute Force",

    "Portscan": "Port Scan",
    "Botnet": "Botnet",

    "Infiltration": "Infiltration",
    "Heartbleed": "Heartbleed",

    "Web Attack - Brute Force": "Web Attack",
    "Web Attack - SQL Injection": "Web Attack",
    "Web Attack - XSS": "Web Attack",
}


def map_label(original_label: str) -> dict:
    label = str(original_label).strip()

    if label.endswith(" - Attempted"):
        parent_label = label.removesuffix(" - Attempted")
        family = ATTACK_FAMILY_MAP.get(parent_label)

        return {
            "original_label": label,
            "attack_family": family or "UNRESOLVED",
            "attempted": True,
            "evaluation_status": "EXCLUDE_PRIMARY"
        }

    if label == "Infiltration - Portscan":
        return {
            "original_label": label,
            "attack_family": "Infiltration-Portscan",
            "attempted": False,
            "evaluation_status": "SENSITIVITY_ONLY"
        }

    family = ATTACK_FAMILY_MAP.get(label)

    if family is None:
        return {
            "original_label": label,
            "attack_family": "UNRESOLVED",
            "attempted": False,
            "evaluation_status": "REVIEW_REQUIRED"
        }

    return {
        "original_label": label,
        "attack_family": family,
        "attempted": False,
        "evaluation_status": "INCLUDE_PRIMARY"
    }
