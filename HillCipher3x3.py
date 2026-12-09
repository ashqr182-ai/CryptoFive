# Python3 code to implement Hill Cipher (Encryption + Decryption)

keyMatrix = [[0] * 3 for i in range(3)]

# Generate vector for the message
messageVector = [[0] for i in range(3)]

# Generate vector for the cipher
cipherMatrix = [[0] for i in range(3)]

# Following function generates the
# key matrix for the key string
def getKeyMatrix(key):
    k = 0
    for i in range(3):
        for j in range(3):
            keyMatrix[i][j] = ord(key[k]) % 65
            k += 1

# Following function encrypts the message
def encrypt(messageVector):
    for i in range(3):
        for j in range(1):
            cipherMatrix[i][j] = 0
            for x in range(3):
                cipherMatrix[i][j] += (keyMatrix[i][x] *
                                       messageVector[x][j])
            cipherMatrix[i][j] = cipherMatrix[i][j] % 26

def HillCipher(message, key):

    # Get key matrix from the key string
    getKeyMatrix(key)

    # Generate vector for the message
    for i in range(3):
        messageVector[i][0] = ord(message[i]) % 65

    # Following function generates
    # the encrypted vector
    encrypt(messageVector)

    # Generate the encrypted text
    # from the encrypted vector
    CipherText = []
    for i in range(3):
        CipherText.append(chr(cipherMatrix[i][0] + 65))

    # Finally print the ciphertext
    print("Ciphertext: ", "".join(CipherText))


# ---------------- Decryption part ----------------

# Find modular inverse
def modInverse(a):
    a %= 26
    for x in range(1, 26):
        if (a * x) % 26 == 1:
            return x
    return 1

# Compute inverse key matrix
def inverseKey(key):
    invKey = [[0] * 3 for i in range(3)]

    det = (key[0][0] * (key[1][1] * key[2][2] - key[1][2] * key[2][1]) -
           key[0][1] * (key[1][0] * key[2][2] - key[1][2] * key[2][0]) +
           key[0][2] * (key[1][0] * key[2][1] - key[1][1] * key[2][0]))

    det = (det % 26 + 26) % 26

    invDet = modInverse(det)

    # Adjoint matrix * inverse determinant
    invKey[0][0] = (key[1][1] * key[2][2] - key[1][2] * key[2][1]) * invDet % 26
    invKey[0][1] = (key[0][2] * key[2][1] - key[0][1] * key[2][2]) * invDet % 26
    invKey[0][2] = (key[0][1] * key[1][2] - key[0][2] * key[1][1]) * invDet % 26

    invKey[1][0] = (key[1][2] * key[2][0] - key[1][0] * key[2][2]) * invDet % 26
    invKey[1][1] = (key[0][0] * key[2][2] - key[0][2] * key[2][0]) * invDet % 26
    invKey[1][2] = (key[0][2] * key[1][0] - key[0][0] * key[1][2]) * invDet % 26

    invKey[2][0] = (key[1][0] * key[2][1] - key[1][1] * key[2][0]) * invDet % 26
    invKey[2][1] = (key[0][1] * key[2][0] - key[0][0] * key[2][1]) * invDet % 26
    invKey[2][2] = (key[0][0] * key[1][1] - key[0][1] * key[1][0]) * invDet % 26

    return invKey

# Decrypt cipher and return message
def decrypt(cipher, key):
    getKeyMatrix(key)

    invKey = inverseKey(keyMatrix)

    # Convert cipher to numbers
    cipherVector = [ord(cipher[i]) % 65 for i in range(3)]
    decVector = [0] * 3

    # Matrix multiplication
    for i in range(3):
        decVector[i] = 0
        for j in range(3):
            decVector[i] += invKey[i][j] * cipherVector[j]
        decVector[i] = (decVector[i] % 26 + 26) % 26

    result = ""
    for x in decVector:
        result += chr(x + 65)
    return result


# Driver Code
def main():
    while True:
        print("\n===== HILL CIPHER =====")
        print("1. Encryption")
        print("2. Decryption")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == "1":
            message = input("Enter message (3 letters): ").strip().upper()
            key = input("Enter key (9 letters): ").strip().upper()
            if len(message) != 3 or len(key) != 9:
                print("Message must be 3 letters and key must be 9 letters!")
                continue
            HillCipher(message, key)

        elif choice == "2":
            cipher = input("Enter ciphertext (3 letters): ").strip().upper()
            key = input("Enter key (9 letters): ").strip().upper()
            if len(cipher) != 3 or len(key) != 9:
                print("Ciphertext must be 3 letters and key must be 9 letters!")
                continue
            result = decrypt(cipher, key)
            print("Decrypted Text: ", result)

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid choice! Please enter 1, 2 or 3.")

if __name__ == "__main__":
    main()
