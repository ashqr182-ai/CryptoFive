# Python3 program: Multi Rail Fence Cipher
# Menu repeats until the user chooses Exit

# function to encrypt a message using ONE rail fence round
def encryptRailFence(text, key):

    if key <= 1:
        return text

    rail = [['\n' for i in range(len(text))]
                for j in range(key)]

    dir_down = False
    row, col = 0, 0

    for i in range(len(text)):
        if (row == 0) or (row == key - 1):
            dir_down = not dir_down

        rail[row][col] = text[i]
        col += 1

        if dir_down:
            row += 1
        else:
            row -= 1

    result = []
    for i in range(key):
        for j in range(len(text)):
            if rail[i][j] != '\n':
                result.append(rail[i][j])
    return "".join(result)


# function to decrypt ONE rail fence round
def decryptRailFence(cipher, key):

    if key <= 1:
        return cipher

    rail = [['\n' for i in range(len(cipher))]
                for j in range(key)]

    dir_down = None
    row, col = 0, 0

    # mark the zig-zag places with '*'
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False

        rail[row][col] = '*'
        col += 1

        if dir_down:
            row += 1
        else:
            row -= 1

    # fill the marked places row by row
    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if (rail[i][j] == '*') and (index < len(cipher)):
                rail[i][j] = cipher[index]
                index += 1

    # read in zig-zag manner
    result = []
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False

        if rail[row][col] != '*':
            result.append(rail[row][col])
            col += 1

        if dir_down:
            row += 1
        else:
            row -= 1
    return "".join(result)


# MULTI RAIL FENCE ENCRYPTION (keys in order)
def encryptMultiRailFence(text, keys):
    for key in keys:
        text = encryptRailFence(text, key)
        print("  after key", key, "->", repr(text))
    return text


# MULTI RAIL FENCE DECRYPTION (keys in reverse order)
def decryptMultiRailFence(cipher, keys):
    for key in reversed(keys):
        cipher = decryptRailFence(cipher, key)
        print("  undo key", key, "->", repr(cipher))
    return cipher


# read the keys from the user (keeps asking until valid)
def readKeys():
    while True:
        raw = input("Enter the keys (rails) separated by commas, e.g. 2,3,4: ")
        try:
            keys = [int(k.strip()) for k in raw.split(",")]
            if all(k >= 2 for k in keys):
                return keys
            print("Every key must be 2 or more.")
        except ValueError:
            print("Use only numbers separated by commas.")


# Driver code
if __name__ == "__main__":
    print("=== Multi Rail Fence Cipher ===")

    # the loop runs until the user chooses Exit
    while True:
        print("\nMenu:")
        print("  e - Encrypt")
        print("  d - Decrypt")
        print("  x - Exit")
        mode = input("Choose (e/d/x): ").strip().lower()

        if mode == "x":
            print("Goodbye!")
            break

        elif mode == "e" or mode == "d":
            # step 1: keys
            keys = readKeys()

            # step 2: text
            text = input("Enter the text: ")
            if text == "":
                print("Text cannot be empty.")
                continue

            # step 3: run
            print()
            if mode == "e":
                result = encryptMultiRailFence(text, keys)
                print("\nCipher text:", repr(result))
            else:
                result = decryptMultiRailFence(text, keys)
                print("\nPlain text :", repr(result))

        else:
            print("Invalid choice. Enter e, d or x.")
