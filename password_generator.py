"""Secure random password generator."""

import secrets
import string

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
        print("\nYour password:", generate_password(length, use_symbols))
    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
