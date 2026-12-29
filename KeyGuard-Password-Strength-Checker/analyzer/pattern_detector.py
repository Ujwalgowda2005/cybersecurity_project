import re

SEQUENCES = ("12345", "23456", "34567", "45678", "56789", "abcdef", "bcdefg", "cdefgh", "qwerty", "asdfgh")


def detect_patterns(password):
    value = password.lower()
    findings = []
    if any(sequence in value for sequence in SEQUENCES):
        findings.append("Contains a predictable sequence.")
    if re.search(r"(.)\1{3,}", password):
        findings.append("Contains four or more repeated characters in a row.")
    if re.search(r"(password|welcome|admin)", value):
        findings.append("Contains a commonly used password word.")
    return findings
