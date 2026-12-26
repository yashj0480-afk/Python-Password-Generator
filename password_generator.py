"""Secure random password generator."""

import secrets
import string


def check_strength(password):
    score = 0

    if len(password) >= 12:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(not c.isalnum() for c in password):
        score += 1

    if score == 5:
        return "Strong"
    elif score >= 3:
        return "Medium"
    else:
        return "Weak"


SYMBOLS = "!@#$%^&*()-_=+?"


def generate_password(length=16, use_symbols=True):
    groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
    if use_symbols:
        groups.append(SYMBOLS)

    if length < len(groups):
        raise ValueError(f"Length must be at least {len(groups)}.")

    pool = "".join(groups)
    # One character from each group, then fill the rest from the full pool
    chars = [secrets.choice(group) for group in groups]
    chars += [secrets.choice(pool) for _ in range(length - len(groups))]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def main():
    try:
        length = int(input("Password length (default 16): ") or 16)
        use_symbols = input("Include symbols? (Y/n): ").strip().lower() != "n"
        password = generate_password(length, use_symbols)
        print("\nYour password:", password)
        print("Strength:", check_strength(password))
    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
