# Variant Beaufort Cipher (menu driven, user input)
#
# Formula:  C = (P - K) mod 26   (encryption)
#           P = (C + K) mod 26   (decryption)
# Unlike the standard Beaufort, encryption and decryption use different
# formulas (variant Beaufort = Vigenere with encrypt and decrypt swapped).
# Uppercase and lowercase are both supported; the key is case-insensitive.
# Non-letters (spaces, digits, punctuation) are kept as they are.


# Repeat the key so there is one key letter for every letter in the message.
# Non-letters in the key are ignored and the key is converted to uppercase.
def generate_key(msg, key):
    key = [k.upper() for k in key if k.isalpha()]
    letters = sum(1 for ch in msg if ch.isalpha())
    return [key[i % len(key)] for i in range(letters)]


# Shift every letter X by its key letter K: (X + sign * K) mod 26
# sign = -1 for encryption, +1 for decryption
def shift(msg, key, sign):
    result = []
    key = generate_key(msg, key)
    j = 0                                   # position in the key
    for char in msg:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            k = ord(key[j]) - ord('A')      # key letter value (A=0 ... Z=25)
            x = ord(char) - base            # message letter value
            result.append(chr((x + sign * k) % 26 + base))
            j += 1
        else:
            result.append(char)
    return "".join(result)


# Encrypt plaintext: C = (P - K) mod 26
def encrypt_beaufort(plaintext, key):
    return shift(plaintext, key, -1)


# Decrypt ciphertext: P = (C + K) mod 26
def decrypt_beaufort(ciphertext, key):
    return shift(ciphertext, key, +1)


# Ask for text until the user enters something that is not blank
def read_text(prompt):
    while True:
        text = input(prompt)
        if text.strip():
            return text
        print("  Error: text cannot be empty.")


# Ask for a key until it contains at least one letter
def read_key(prompt):
    while True:
        key = input(prompt).strip()
        if any(ch.isalpha() for ch in key):
            return key
        print("  Error: key must contain at least one letter (A-Z).")


if __name__ == "__main__":
    key = None              # no key until the user sets one
    last_result = None      # last encrypted text, offered when decrypting

    try:
        while True:
            print("\n========== VARIANT BEAUFORT CIPHER ==========")
            print(f"Current key: {key if key else '(not set)'}")
            print("1. Set Key")
            print("2. Encrypt Message")
            print("3. Decrypt Message")
            print("4. Exit")
            choice = input("Enter your choice (1-4): ").strip()

            if choice == "1":
                key = read_key("Enter key (letters): ")
                print(f"Key set to: {key}")

            elif choice == "2":
                if key is None:
                    print("Error: set a key first (option 1).")
                    continue
                plaintext = read_text("Enter message to encrypt: ")
                ciphertext = encrypt_beaufort(plaintext, key)
                last_result = ciphertext
                print(f"Encrypted Text: {ciphertext}")

            elif choice == "3":
                if key is None:
                    print("Error: set a key first (option 1).")
                    continue
                if last_result is not None:
                    text = input(f"Enter message to decrypt [Enter = {last_result}]: ")
                    if not text.strip():
                        text = last_result
                else:
                    text = read_text("Enter message to decrypt: ")
                plaintext = decrypt_beaufort(text, key)
                print(f"Decrypted Text: {plaintext}")

            elif choice == "4":
                print("Goodbye!")
                break

            else:
                print("Error: invalid choice. Please enter 1 to 4.")

    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")