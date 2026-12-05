import secrets

def xor_cipher(data: bytes, key: bytes) -> bytes:
    # If the key is shorter than the data, it repeats
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))

def get_key(text_len):
    choice = input("Enter your own key (1) or auto-generate (2)? ")
    if choice == "1":
        key = input("Enter your key: ").encode()
        if not key:
            print("Key cannot be empty, auto-generating one instead.")
            key = secrets.token_bytes(text_len)
    else:
        key = secrets.token_bytes(text_len)
    return key

def encrypt():
    text = input("Enter text: ").encode()
    key = get_key(len(text))
    cipher = xor_cipher(text, key)
    print("\nEncrypted (hex):", cipher.hex())
    print("Key (hex)      :", key.hex())
    print("Keep both safe, you need them to decrypt.")

def decrypt():
    cipher_hex = input("Enter encrypted text (hex): ").strip()
    key_hex = input("Enter key (hex): ").strip()
    try:
        plain = xor_cipher(bytes.fromhex(cipher_hex), bytes.fromhex(key_hex))
        print("\nDecrypted:", plain.decode())
    except ValueError:
        print("Invalid hex or wrong key.")

while True:
    print("\n1. Encrypt   2. Decrypt   3. Exit")
    option = input("Choose: ")
    if option == "1":
        encrypt()
    elif option == "2":
        decrypt()
    elif option == "3":
        break
    else:
        print("Invalid option.")
