def analyze_log(content):

    findings = []

    content = content.lower()

    if "powershell" in content:
        findings.append(
            "Suspicious PowerShell execution detected."
        )

    if "encoded command" in content:
        findings.append(
            "Possible obfuscated command execution."
        )

    if "privilege escalation" in content:
        findings.append(
            "Potential privilege escalation activity."
        )

    if "185.220" in content:
        findings.append(
            "Connection to suspicious IP address."
        )

    if not findings:
        findings.append(
            "No obvious threats detected."
        )

    return "\n".join(findings)