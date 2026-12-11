# Playfair Cipher (menu driven, user input)
#
# Rules (5x5 key matrix, I and J share one cell):
#   Same row    -> take the letter to the right (encrypt) / left (decrypt)
#   Same column -> take the letter below (encrypt) / above (decrypt)
#   Rectangle   -> swap columns (same rule for encrypt and decrypt)

ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"      # 25 letters, no J


# Build the 5x5 key matrix: key letters first, then the rest of the alphabet
def generate_key_matrix(key):
    key = key.upper().replace("J", "I")

    result = ""
    for ch in key + ALPHABET:
        if ch in ALPHABET and ch not in result:
            result += ch

    matrix = []
    for i in range(0, 25, 5):
        matrix.append(list(result[i:i+5]))

    return matrix


# Return (row, column) of a letter in the matrix
def find_position(matrix, ch):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == ch:
                return i, j


# Prepare plaintext: uppercase, J -> I, letters only, split into pairs,
# insert X between double letters and add X if the length is odd
def prepare_text(text):
    text = text.upper().replace("J", "I")
    text = "".join(ch for ch in text if ch in ALPHABET)

    result = ""
    i = 0

    while i < len(text):
        a = text[i]

        if i + 1 == len(text):
            result += a + "X"
            i += 1

        elif text[i] == text[i+1]:
            result += a + "X"
            i += 1

        else:
            result += a + text[i+1]
            i += 2

    return result


# Encrypt (mode "E") or decrypt (mode "D") text that is already in pairs
def playfair(text, matrix, mode):
    result = ""

    for i in range(0, len(text), 2):
        a = text[i]
        b = text[i+1]

        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            if mode == "E":
                result += matrix[r1][(c1+1)%5]
                result += matrix[r2][(c2+1)%5]
            else:
                result += matrix[r1][(c1-1)%5]
                result += matrix[r2][(c2-1)%5]

        elif c1 == c2:
            if mode == "E":
                result += matrix[(r1+1)%5][c1]
                result += matrix[(r2+1)%5][c2]
            else:
                result += matrix[(r1-1)%5][c1]
                result += matrix[(r2-1)%5][c2]

        else:
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result


# Print the key matrix as a 5x5 grid
def print_matrix(matrix):
    print("\nKey Matrix:")
    for row in matrix:
        print("  " + " ".join(row))


# Split text into pairs for display, e.g. "HELXLO" -> "HE LX LO"
def pairs(text):
    return " ".join(text[i:i+2] for i in range(0, len(text), 2))


# Ask for a key until it contains at least one letter
def read_key():
    while True:
        key = input("Enter key: ").strip()
        if any(ch.upper() in ALPHABET + "J" for ch in key):
            return key
        print("  Error: key must contain at least one letter (A-Z).")


# Ask for plaintext until it contains at least one letter
def read_plaintext():
    while True:
        text = input("Enter plaintext: ")
        if prepare_text(text):
            return text
        print("  Error: plaintext must contain at least one letter (A-Z).")


# Ask for ciphertext: letters only (spaces allowed), even number of letters
def read_ciphertext(default=None):
    while True:
        if default:
            text = input(f"Enter ciphertext [Enter = {default}]: ")
            if not text.strip():
                return default
        else:
            text = input("Enter ciphertext: ")

        cleaned = text.upper().replace("J", "I").replace(" ", "")
        if not cleaned:
            print("  Error: ciphertext cannot be empty.")
        elif any(ch not in ALPHABET for ch in cleaned):
            print("  Error: ciphertext must contain only letters A-Z.")
        elif len(cleaned) % 2 != 0:
            print("  Error: ciphertext must have an even number of letters.")
        else:
            return cleaned


if __name__ == "__main__":
    key = None
    matrix = None
    last_cipher = None      # last encrypted text, offered when decrypting

    try:
        while True:
            print("\n========== PLAYFAIR CIPHER ==========")
            print(f"Current key: {key if key else '(not set)'}")
            print("1. Set Key")
            print("2. Encrypt Message")
            print("3. Decrypt Message")
            print("4. Show Key Matrix")
            print("5. Exit")
            choice = input("Enter your choice (1-5): ").strip()

            if choice == "1":
                key = read_key()
                matrix = generate_key_matrix(key)
                last_cipher = None      # old ciphertext belongs to old key
                print_matrix(matrix)

            elif choice == "2":
                if matrix is None:
                    print("Error: set a key first (option 1).")
                    continue
                text = read_plaintext()
                prepared = prepare_text(text)
                cipher = playfair(prepared, matrix, "E")
                last_cipher = cipher
                print(f"Prepared Text : {pairs(prepared)}")
                print(f"Encrypted Text: {pairs(cipher)}")

            elif choice == "3":
                if matrix is None:
                    print("Error: set a key first (option 1).")
                    continue
                cipher = read_ciphertext(last_cipher)
                decrypted = playfair(cipher, matrix, "D")
                print(f"Decrypted Text: {pairs(decrypted)}")
                print("(Remove filler X's and read J for I where needed.)")

            elif choice == "4":
                if matrix is None:
                    print("Error: set a key first (option 1).")
                    continue
                print_matrix(matrix)

            elif choice == "5":
                print("Goodbye!")
                break

            else:
                print("Error: invalid choice. Please enter 1 to 5.")

    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")