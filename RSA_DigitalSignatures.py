# Python Program for implementation of RSA Algorithm (menu based)

def power(base, expo, m):
    res = 1
    base = base % m
    while expo > 0:
        if expo & 1:
            res = (res * base) % m
        base = (base * base) % m
        expo = expo // 2
    return res

# Function to find modular inverse of e modulo phi(n)
# Here we are calculating phi(n) using Hit and Trial Method
# but we can optimize it using Extended Euclidean Algorithm
def modInverse(e, phi):
    for d in range(2, phi):
        if (e * d) % phi == 1:
            return d
    return -1

# RSA Key Generation
def generateKeys(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)

    # Choose e, where 1 < e < phi(n) and gcd(e, phi(n)) == 1
    e = 0
    for e in range(2, phi):
        if gcd(e, phi) == 1:
            break

    # Compute d such that e * d ≡ 1 (mod phi(n))
    d = modInverse(e, phi)

    return e, d, n

# Function to calculate gcd
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Encrypt message using public key (e, n)
def encrypt(m, e, n):
    return power(m, e, n)

# Decrypt message using private key (d, n)
def decrypt(c, d, n):
    return power(c, d, n)

# Sign message using private key (d, n)
def sign(m, d, n):
    return power(m, d, n)

# Verify signature using public key (e, n)
def verify(m, s, e, n):
    return power(s, e, n) == m

# Main execution
if __name__ == "__main__":

    e = d = n = None    # keys are empty until generated

    while True:
        print("\n===== RSA MENU =====")
        print("1. Generate Keys")
        print("2. Encrypt Message")
        print("3. Decrypt Message")
        print("4. Show Keys")
        print("5. Sign Message")
        print("6. Verify Signature")
        print("7. Exit")
        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            # Take primes from user
            p = int(input("Enter prime number p: "))
            q = int(input("Enter prime number q: "))

            # Key Generation
            e, d, n = generateKeys(p, q)
            print(f"Public Key (e, n): ({e}, {n})")
            print(f"Private Key (d, n): ({d}, {n})")

        elif choice == "2":
            if n is None:
                print("Generate keys first (option 1).")
                continue

            # Message from user (must be less than n)
            M = int(input(f"Enter message (number less than {n}): "))
            print(f"Original Message: {M}")

            # Encrypt the message
            C = encrypt(M, e, n)
            print(f"Encrypted Message: {C}")

        elif choice == "3":
            if n is None:
                print("Generate keys first (option 1).")
                continue

            # Ciphertext from user
            C = int(input("Enter encrypted message: "))

            # Decrypt the message
            decrypted = decrypt(C, d, n)
            print(f"Decrypted Message: {decrypted}")

        elif choice == "4":
            if n is None:
                print("No keys generated yet.")
            else:
                print(f"Public Key (e, n): ({e}, {n})")
                print(f"Private Key (d, n): ({d}, {n})")

        elif choice == "5":
            if n is None:
                print("Generate keys first (option 1).")
                continue

            # Message from user (must be less than n)
            M = int(input(f"Enter message to sign (number less than {n}): "))

            # Sign the message
            S = sign(M, d, n)
            print(f"Digital Signature: {S}")

        elif choice == "6":
            if n is None:
                print("Generate keys first (option 1).")
                continue

            # Message and signature from user
            M = int(input("Enter message: "))
            S = int(input("Enter signature: "))

            # Verify the signature
            if verify(M, S, e, n):
                print("Signature is VALID")
            else:
                print("Signature is INVALID")

        elif choice == "7":
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Please enter 1 to 7.")