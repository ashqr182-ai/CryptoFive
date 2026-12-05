"""
Vigenere Cipher - Encryption and Decryption
Information Security Group Project

This program encrypts and decrypts alphabetic messages using the
Vigenere cipher. Spaces, numbers, and punctuation are preserved.
"""

def validate_key(key):
    """Return the key in uppercase after checking it contains letters only."""
    key = key.strip()
    if not key or not key.isalpha():
        raise ValueError("The key must contain letters only.")
    return key.upper()


def vigenere_encrypt(plaintext, key):
    """Encrypt plaintext using the Vigenere cipher."""
    key = validate_key(key)
    ciphertext = []
    key_index = 0

    for char in plaintext:
        if char.isalpha():
            # Keep the original letter case.
            base = ord('A') if char.isupper() else ord('a')
            plain_value = ord(char) - base
            key_value = ord(key[key_index % len(key)]) - ord('A')

            cipher_value = (plain_value + key_value) % 26
            ciphertext.append(chr(cipher_value + base))
            key_index += 1
        else:
            # Do not encrypt spaces, digits, or punctuation.
            ciphertext.append(char)

    return ''.join(ciphertext)


def vigenere_decrypt(ciphertext, key):
    """Decrypt ciphertext using the Vigenere cipher."""
    key = validate_key(key)
    plaintext = []
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            cipher_value = ord(char) - base
            key_value = ord(key[key_index % len(key)]) - ord('A')

            plain_value = (cipher_value - key_value) % 26
            plaintext.append(chr(plain_value + base))
            key_index += 1
        else:
            plaintext.append(char)

    return ''.join(plaintext)


def main():
    print("=" * 45)
    print("       VIGENERE CIPHER PROGRAM")
    print("=" * 45)

    while True:
        print("\nChoose an operation:")
        print("1. Encryption")
        print("2. Decryption")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            message = input("Enter plaintext: ")
            key = input("Enter secret key: ")
            try:
                result = vigenere_encrypt(message, key)
                print("Encrypted message:", result)
            except ValueError as error:
                print("Error:", error)

        elif choice == "2":
            message = input("Enter ciphertext: ")
            key = input("Enter secret key: ")
            try:
                result = vigenere_decrypt(message, key)
                print("Decrypted message:", result)
            except ValueError as error:
                print("Error:", error)

        elif choice == "3":
            print("Program ended.")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
