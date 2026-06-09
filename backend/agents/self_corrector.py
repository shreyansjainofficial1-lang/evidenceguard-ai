
def self_correct(
    findings,
    verification
):

    if "50" in verification:

        findings += (
            "\nRe-analysis recommended."
        )

    return findings