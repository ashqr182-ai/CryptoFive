"""
Hill Cipher (2x2) - Member 2
==============================
Encryption:  C = K x P  (mod 26)
Decryption:  P = K^-1 x C  (mod 26)

Letters become numbers: A=0, B=1, ..., Z=25.
Text is split into pairs; each pair is a column vector [p1, p2].
The key K = [[a, b], [c, d]] must be invertible mod 26:
gcd(det(K), 26) = 1, i.e. det mod 26 is odd and not 13.
"""

from math import gcd


def mod_inverse(a, m=26):
    """Find x such that (a * x) % m == 1. Returns None if no inverse exists."""
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None


def determinant(key):
    """det(K) = ad - bc, reduced mod 26."""
    (a, b), (c, d) = key
    return (a * d - b * c) % 26


def check_key(key):
    """Raise an error if the key matrix cannot be inverted mod 26."""
    det = determinant(key)
    if gcd(det, 26) != 1:
        raise ValueError(f"Invalid key: det mod 26 = {det}, which has no inverse "
                         f"(it must be odd and not 13).")
    return det


def inverse_key(key):
    """K^-1 = det^-1 x [[d, -b], [-c, a]]  (mod 26)."""
    det = check_key(key)
    det_inv = mod_inverse(det)
    (a, b), (c, d) = key
    return [[(det_inv * d) % 26, (det_inv * -b) % 26],
            [(det_inv * -c) % 26, (det_inv * a) % 26]]


def prepare(text):
    """Keep letters A-Z only, make uppercase, pad odd length with 'X'."""
    letters = "".join(ch for ch in text.upper() if ch.isalpha() and ch.isascii())
    if len(letters) % 2 == 1:
        letters += "X"
    return letters


def apply_matrix(text, key, show_steps=False):
    """Multiply every letter pair by the key matrix, mod 26."""
    (a, b), (c, d) = key
    result = ""
    for i in range(0, len(text), 2):
        p1 = ord(text[i]) - 65          # 'A' = 65 in ASCII, so A -> 0
        p2 = ord(text[i + 1]) - 65
        c1 = (a * p1 + b * p2) % 26     # row 1 of K x P
        c2 = (c * p1 + d * p2) % 26     # row 2 of K x P
        result += chr(c1 + 65) + chr(c2 + 65)
        if show_steps:
            print(f"  Block '{text[i]}{text[i+1]}' = [{p1}, {p2}]")
            print(f"    row 1: ({a}x{p1}) + ({b}x{p2}) = {a*p1 + b*p2} mod 26 = {c1} -> {chr(c1 + 65)}")
            print(f"    row 2: ({c}x{p1}) + ({d}x{p2}) = {c*p1 + d*p2} mod 26 = {c2} -> {chr(c2 + 65)}")
    return result


def encrypt(plaintext, key, show_steps=False):
    check_key(key)
    text = prepare(plaintext)
    if not text:
        raise ValueError("Plaintext must contain at least one letter.")
    return apply_matrix(text, key, show_steps)


def decrypt(ciphertext, key, show_steps=False):
    k_inv = inverse_key(key)
    if show_steps:
        print(f"  det = {determinant(key)}, det^-1 = {mod_inverse(determinant(key))}")
        print(f"  K^-1 = {k_inv}")
    text = prepare(ciphertext)
    if not text:
        raise ValueError("Ciphertext must contain at least one letter.")
    return apply_matrix(text, k_inv, show_steps)


def read_key():
    """Ask the user for the 4 numbers of the 2x2 key matrix."""
    print("Enter the 2x2 key matrix [[a, b], [c, d]]:")
    nums = [int(input(f"  {name} = ")) for name in "abcd"]
    return [[nums[0], nums[1]], [nums[2], nums[3]]]


def main():
    print("=== Hill Cipher (2x2) ===")
    while True:
        choice = input("\n1) Encrypt  2) Decrypt  3) Exit\nChoose: ").strip()
        if choice == "3":
            break
        if choice not in ("1", "2"):
            print("Please choose 1, 2 or 3.")
            continue
        try:
            text = input("Enter plaintext: " if choice == "1" else "Enter ciphertext: ")
            key = read_key()
            print(f"  det(K) = {determinant(key)} (mod 26)")
            if choice == "1":
                print("Ciphertext:", encrypt(text, key, show_steps=True))
            else:
                print("Plaintext:", decrypt(text, key, show_steps=True))
        except ValueError as err:
            print("Error:", err)


if __name__ == "__main__":
    main()