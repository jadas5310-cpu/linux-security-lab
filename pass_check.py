#!/usr/bin/env python3
import getpass
import math
import string

def calculate_entropy(password: str) -> float:
    pool = 0
    if any(c in string.ascii_lowercase for c in password):
        pool += 26
    if any(c in string.ascii_uppercase for c in password):
        pool += 26
    if any(c in string.digits for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += 32
    if pool == 0:
        return 0.0
    return len(password) * math.log2(pool)

def main():
    pw = getpass.getpass("Enter a test password to analyze (hidden): ")
    entropy = calculate_entropy(pw)

    if entropy < 40:
        rating = "WEAK (Easily cracked)"
    elif entropy < 65:
        rating = "MODERATE (Acceptable for low-risk accounts)"
    elif entropy < 85:
        rating = "STRONG (Good for primary accounts)"
    else:
        rating = "VERY STRONG (Resistant to brute-force)"

    print(f"Length: {len(pw)} chars | Entropy: {entropy:.1f} bits | Rating: {rating}")

if __name__ == "__main__":
    main()

