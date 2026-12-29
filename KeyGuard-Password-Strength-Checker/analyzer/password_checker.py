from pathlib import Path
import re

COMMON_FILE = Path(__file__).resolve().parent.parent / "data" / "common_passwords.txt"


def load_common_passwords(path=COMMON_FILE):
    try:
        return {line.strip().lower() for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()}
    except FileNotFoundError:
        return set()


def analyze_password(password, common_passwords=None):
    if not isinstance(password, str):
        raise TypeError("Password must be text.")
    common_passwords = common_passwords if common_passwords is not None else load_common_passwords()

    length = len(password)
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_number = any(ch.isdigit() for ch in password)
    has_special = any(not ch.isalnum() and not ch.isspace() for ch in password)
    is_common = password.lower() in common_passwords if password else False
    repeated = bool(re.search(r"(.)\1{3,}", password))
    sequential = any(seq in password.lower() for seq in ("12345", "23456", "34567", "45678", "56789", "abcde", "bcdef", "cdefg", "qwerty"))

    score = 0
    score += min(length * 3, 45)
    score += 10 if has_upper else 0
    score += 10 if has_lower else 0
    score += 10 if has_number else 0
    score += 10 if has_special else 0
    score -= 45 if is_common else 0
    score -= 20 if sequential else 0
    score -= 15 if repeated else 0
    score = max(0, min(100, score))

    if not password or length < 8 or is_common or sequential or score < 45:
        strength = "Weak"
    elif length >= 15 and score >= 75 and not repeated:
        strength = "Strong"
    else:
        strength = "Medium"

    return {
        "length": length,
        "uppercase": has_upper,
        "lowercase": has_lower,
        "numbers": has_number,
        "special": has_special,
        "common": is_common,
        "sequential": sequential,
        "repeated": repeated,
        "score": score,
        "strength": strength,
    }
