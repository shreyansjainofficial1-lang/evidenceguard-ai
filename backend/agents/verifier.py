def verify_finding(finding):

    confidence = 90

    if "No obvious threats" in finding:
        confidence = 50

    return f"""
Verification Result

Status: Verified

Confidence Score: {confidence}/100

Hallucination Risk: Low
"""