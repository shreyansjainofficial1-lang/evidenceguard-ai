def calculate_confidence(content):

    score = 40

    content = content.lower()

    if "powershell" in content:
        score += 20

    if "encoded command" in content:
        score += 20

    if "privilege escalation" in content:
        score += 20

    if "185.220" in content:
        score += 20

    return min(score, 100)