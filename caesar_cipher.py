"""
Caesar Shift Cipher
===================
Encryption:  C = (P + k) mod 26
Decryption:  P = (C - k) mod 26

Letters become numbers: A=0, B=1, ..., Z=25.
Each letter is shifted forward by the key k (0-25).
Non-letters (spaces, digits, punctuation) are kept as they are.
"""


def check_key(key):
    """Raise an error if the shift key is not a whole number from 0 to 25."""
    if not isinstance(key, int) or not 0 <= key <= 25:
        raise ValueError(f"Invalid key: {key}. It must be a whole number from 0 to 25.")
    return key


def shift_text(text, shift, show_steps=False):
    """Shift every letter by 'shift' positions, mod 26. Keep case and non-letters."""
    result = ""
    for ch in text:
        if ch.isalpha() and ch.isascii():
            base = 65 if ch.isupper() else 97     # 'A' = 65, 'a' = 97 in ASCII
            p = ord(ch) - base                    # letter -> number (A=0)
            c = (p + shift) % 26                  # the Caesar formula
            new_ch = chr(c + base)
            result += new_ch
            if show_steps:
                print(f"  '{ch}' = {p}: ({p} + {shift}) mod 26 = {c} -> '{new_ch}'")
        else:
            result += ch
    return result


def encrypt(plaintext, key, show_steps=False):
    check_key(key)
    if not any(ch.isalpha() for ch in plaintext):
        raise ValueError("Plaintext must contain at least one letter.")
    return shift_text(plaintext, key, show_steps)


def decrypt(ciphertext, key, show_steps=False):
    check_key(key)
    if not any(ch.isalpha() for ch in ciphertext):
        raise ValueError("Ciphertext must contain at least one letter.")
    if show_steps:
        print(f"  Decrypting = shifting back by {key} (same as shifting forward by {(-key) % 26})")
    return shift_text(ciphertext, -key, show_steps)


def brute_force(ciphertext):
    """Try all 26 possible keys (useful to break a Caesar cipher without the key)."""
    for key in range(26):
        print(f"  Key {key:2d}: {shift_text(ciphertext, -key)}")


def read_key():
    """Ask the user for the shift key."""
    return int(input("Enter the shift key (0-25): "))


def main():
    print("=== Caesar Shift Cipher ===")
    while True:
        choice = input("\n1) Encrypt  2) Decrypt  3) Brute force  4) Exit\nChoose: ").strip()
        if choice == "4":
            break
        if choice not in ("1", "2", "3"):
            print("Please choose 1, 2, 3 or 4.")
            continue
        try:
            if choice == "3":
                text = input("Enter ciphertext: ")
                brute_force(text)
                continue
            text = input("Enter plaintext: " if choice == "1" else "Enter ciphertext: ")
            key = read_key()
            if choice == "1":
                print("Ciphertext:", encrypt(text, key, show_steps=True))
            else:
                print("Plaintext:", decrypt(text, key, show_steps=True))
        except ValueError as err:
            print("Error:", err)


if __name__ == "__main__":
    main()
