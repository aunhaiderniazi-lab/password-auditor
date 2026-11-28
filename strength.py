"""Password Strength Auditor - scoring logic.

Scoring idea: estimate how many guesses a password would take from its
length and character variety (entropy), then apply a few common-sense
penalties for patterns that attackers try first.

Author: Aun Haider Niazi (FUSST)
"""

import math

# A small built-in list of very common passwords (checked case-insensitively).
COMMON_PASSWORDS = {
    "password", "123456", "qwerty", "letmein", "admin",
    "welcome", "monkey", "dragon", "master", "sunshine",
    "password1", "123456789", "football", "iloveyou", "abc123",
    "111111", "12345678", "123123", "password123", "qwerty123",
}

# Common "leetspeak" substitutions, e.g. P@ssw0rd -> password.
LEET_MAP = str.maketrans({"@": "a", "4": "a", "3": "e", "1": "i", "!": "i",
                          "0": "o", "$": "s", "5": "s", "7": "t"})

# Character-class sizes used for entropy estimation.
LOWER = 26
UPPER = 26
DIGIT = 10
SYMBOL = 33

LABELS = ["Very Weak", "Weak", "Fair", "Strong", "Very Strong"]


def _is_common(password: str) -> bool:
    """True if the password is common, including leetspeak variants."""
    plain = password.lower()
    if plain in COMMON_PASSWORDS:
        return True
    # Undo leetspeak, then check again (P@ssw0rd -> password).
    return plain.translate(LEET_MAP) in COMMON_PASSWORDS


def _has_repeats(password: str) -> bool:
    """True if any character repeats 3+ times in a row (e.g. 'aaa', '111')."""
    run = 1
    for prev, cur in zip(password, password[1:]):
        run = run + 1 if cur == prev else 1
        if run >= 3:
            return True
    return False


def _has_sequence(password: str) -> bool:
    """True if there are 3+ characters in a row that step by +1 or -1
    (e.g. 'abc', '123', 'cba', '987')."""
    for a, b, c in zip(password, password[1:], password[2:]):
        if ord(b) - ord(a) == ord(c) - ord(b) and abs(ord(b) - ord(a)) == 1:
            return True
    return False


def analyze(password: str) -> dict:
    """Analyze a password and return strength metrics.

    The password itself is never stored or printed.
    """
    length = len(password)

    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(not c.isalnum() for c in password)

    # Pool size = sum of character classes present.
    pool = 0
    if has_lower:
        pool += LOWER
    if has_upper:
        pool += UPPER
    if has_digit:
        pool += DIGIT
    if has_symbol:
        pool += SYMBOL

    # Entropy estimate in bits. Empty password => 0.0.
    if pool == 0 or length == 0:
        entropy_bits = 0.0
    else:
        entropy_bits = length * math.log2(pool)

    common = _is_common(password)
    repeats = _has_repeats(password)
    sequence = _has_sequence(password)

    # Base score from entropy.
    if entropy_bits < 28:
        score = 0
    elif entropy_bits < 36:
        score = 1
    elif entropy_bits < 60:
        score = 2
    elif entropy_bits < 80:
        score = 3
    else:
        score = 4

    # Penalties.
    if common:
        score = 0                      # known password: always very weak
    if repeats or sequence:
        score = min(score, 2)          # predictable patterns: cap at "Fair"

    score = max(0, min(4, score))      # clamp to 0..4
    label = LABELS[score]

    # Suggestions for improvement.
    suggestions = []
    if length < 8:
        suggestions.append("Use at least 8 characters (12+ is better).")
    if not has_lower:
        suggestions.append("Add lowercase letters.")
    if not has_upper:
        suggestions.append("Add uppercase letters.")
    if not has_digit:
        suggestions.append("Add digits.")
    if not has_symbol:
        suggestions.append("Add symbols (e.g. !@#$%).")
    if common:
        suggestions.append("Avoid common passwords, including simple swaps like P@ssw0rd.")
    if repeats:
        suggestions.append("Avoid repeated characters such as 'aaa' or '111'.")
    if sequence:
        suggestions.append("Avoid sequences such as 'abc' or '123'.")
    if not suggestions:
        suggestions.append("Looks good! Consider a passphrase for extra safety.")

    return {
        "score": score,
        "label": label,
        "length": length,
        "has_lower": has_lower,
        "has_upper": has_upper,
        "has_digit": has_digit,
        "has_symbol": has_symbol,
        "entropy_bits": entropy_bits,
        "common": common,
        "repeats": repeats,
        "sequence": sequence,
        "suggestions": suggestions,
    }
