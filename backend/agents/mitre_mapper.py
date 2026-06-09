MITRE_MAP = {
    "powershell": {
        "id": "T1059.001",
        "name": "PowerShell"
    },
    "privilege escalation": {
        "id": "T1068",
        "name": "Exploitation for Privilege Escalation"
    },
    "encoded command": {
        "id": "T1027",
        "name": "Obfuscated Files or Information"
    }
}

def map_to_mitre(content):

    results = []

    content = content.lower()

    for keyword, data in MITRE_MAP.items():

        if keyword in content:

            results.append(data)

    return results