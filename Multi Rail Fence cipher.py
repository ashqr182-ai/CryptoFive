# Python3 program to illustrate
# Multi Rail Fence Cipher Encryption
# and Decryption

# function to encrypt a message using ONE rail fence round
def encryptRailFence(text, key):

    # a single rail means nothing changes
    if key <= 1:
        return text

    # create the matrix to cipher
    # key = rows, length(text) = columns
    # '\n' marks blank spaces
    rail = [['\n' for i in range(len(text))]
                for j in range(key)]

    # to find the direction
    dir_down = False
    row, col = 0, 0

    for i in range(len(text)):

        # reverse the direction if we've just
        # filled the top or bottom rail
        if (row == 0) or (row == key - 1):
            dir_down = not dir_down

        # fill the corresponding character
        rail[row][col] = text[i]
        col += 1

        # find the next row using direction flag
        if dir_down:
            row += 1
        else:
            row -= 1

    # construct the cipher by reading rail by rail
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

    # mark the places with '*'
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

    # fill the marked places with cipher characters
    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if (rail[i][j] == '*') and (index < len(cipher)):
                rail[i][j] = cipher[index]
                index += 1

    # read the matrix in zig-zag manner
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


# MULTI RAIL FENCE ENCRYPTION
# keys is a list, e.g. [2, 3, 4]
# the output of each round becomes the input of the next
def encryptMultiRailFence(text, keys):
    for key in keys:
        text = encryptRailFence(text, key)
    return text


# MULTI RAIL FENCE DECRYPTION
# apply the keys in REVERSE order to undo the rounds
def decryptMultiRailFence(cipher, keys):
    for key in reversed(keys):
        cipher = decryptRailFence(cipher, key)
    return cipher


# Driver code
if __name__ == "__main__":
    tests = [
        ("attack at once", [2, 3]),
        ("GeeksforGeeks ", [3, 4, 2]),
        ("defend the east wall", [3, 5, 2, 4]),
    ]

    for plain, keys in tests:
        cipher = encryptMultiRailFence(plain, keys)
        back = decryptMultiRailFence(cipher, keys)
        print("Plain text :", repr(plain))
        print("Keys       :", keys)
        print("Cipher text:", repr(cipher))
        print("Decrypted  :", repr(back))
        print("Match      :", back == plain)
        print()
