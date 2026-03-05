#!/usr/bin/env python3
import argparse
import string
from math import gcd
import random
from collections import Counter

ALPHABET = string.ascii_uppercase
M = len(ALPHABET)

# ================================================================
# 1. BRUTE-FORCE ATTACKS
# ================================================================

def caesar_bruteforce(cipher):
    """Try all Caesar shifts and return possible plaintexts."""
    results = []
    for shift in range(1, 26):
        pt = ''.join(
            ALPHABET[(ALPHABET.index(ch) - shift) % M] if ch in ALPHABET else ch
            for ch in cipher.upper()
        )
        results.append((shift, pt))
    return results
def main():
    parser = argparse.ArgumentParser(description="Caesar Cipher Brute Force Tool")
    parser.add_argument("ciphertext", help="Ciphertext to brute-force")
    args = parser.parse_args()

    for shift, pt in caesar_bruteforce(args.ciphertext):
        print(f"[Shift={shift}] {pt}")

if __name__ == "__main__":
    main()
