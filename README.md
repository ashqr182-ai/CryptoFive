# CryptoFive

5-member Information Security project: encryption, decryption and digital signatures with five ciphers, written in Python, plus a web version that shows every step.

- **Course:** Information Security
- **Instructor:** Ms.Ayesha Bibi


## Team

| Member | Roll no. | Cipher | File |
| --- | --- | --- | --- |
| Hurmat Fatima | 25021598-142 | Standard Playfair | `Standard Playfair.py` |
| Zainab Shehzadi | 25021598-190 | Variant Beaufort | `Variant_Beaufort_Cipher.py` |
| Tooba Tariq | 25021598-163 | Multi Rail Fence | `Multi Rail Fence cipher.py` |
| Asma Abbas | 25021598-092 | Hill 3×3 | `HillCipher3x3.py` |
| Ayesha Qaiser | 25021598-053 | RSA digital signatures | `RSA_DigitalSignatures.py` |

## Folder structure

```
CryptoFive/
├── index.html                    Website: all five ciphers, About page and team
├── README.md                     This file
├── Standard Playfair.py          Playfair cipher (Python)
├── Variant_Beaufort_Cipher.py    Variant Beaufort cipher (Python)
├── Multi Rail Fence cipher.py    Multi Rail Fence cipher (Python)
├── HillCipher3x3.py              Hill 3×3 cipher (Python)
└── RSA_DigitalSignatures.py      RSA (Python)
```

## Ciphers

| Cipher | Type | How it works |
| --- | --- | --- |
| Standard Playfair | Digraph substitution | 5×5 key square (I and J share a cell); letter pairs are encrypted with the row, column and rectangle rules. |
| Variant Beaufort | Polyalphabetic substitution | Encrypt C = (P − K) mod 26, decrypt P = (C + K) mod 26. |
| Multi Rail Fence | Transposition | The message is written in a zigzag across rails and read row by row, once per key; decryption undoes the keys in reverse order. |
| Hill 3×3 | Matrix substitution | Each block of 3 letters is multiplied by a 3×3 key matrix mod 26; decryption uses the inverse key matrix. |
| RSA | Public-key (asymmetric) | Keys from two primes p and q. Encrypt C = Mᵉ mod n, decrypt M = Cᵈ mod n, sign S = Mᵈ mod n, verify Sᵉ mod n = M. |

## Website (index.html)

The website runs the same logic as the Python programs in the browser and shows each step: the Playfair key square, Variant Beaufort letter by letter, the rail zigzag, the Hill matrices and the RSA key numbers. It has an About page, one-click examples, a "How it works" box for each cipher and a team page.

- **Open it:** double-click `index.html`. It works in any modern browser, with no internet or installation needed.

## How to run in VS Code

1. **File → Open Folder** and choose the `CryptoFive` folder.
2. **Website:** install the **Live Server** extension (by Ritwick Dey), then right-click `index.html` → **Open with Live Server**.
3. **Python programs:** open **Terminal → New Terminal** and run one at a time:

```
python "Standard Playfair.py"
python Variant_Beaufort_Cipher.py
python "Multi Rail Fence cipher.py"
python HillCipher3x3.py
python RSA_DigitalSignatures.py
```

Use `python3` on a Mac. If `python` is not recognized, install Python 3 from python.org with **"Add Python to PATH"** ticked, then restart VS Code. No extra packages are needed.

## Example inputs and outputs

| Cipher | Key | Input | Output |
| --- | --- | --- | --- |
| Playfair | `playfair example` | `Hide the gold in the tree stump` | `BM OD ZB XD NA BE KU DM UI XM MO UV IF` |
| Playfair | `monarchy` | `instruments` | `GA TL MZ CL RQ XA` |
| Variant Beaufort | `KEY` | `HELLO` | `XANBK` |
| Variant Beaufort | `FORTIFICATION` | `Defend the east wall of the castle` | `Yqolfy lfe lseg rmus ga lfe jseggq` |
| Multi Rail Fence | `3` | `WEAREDISCOVEREDFLEEATONCE` | `WECRLTEERDSOEEFEAOCAIVDEN` |
| Hill 3×3 | `GYBNQKURP` | `ACT` | `POH` |
| RSA | p = 7919, q = 1009 | M = 123 | e = 5, d = 1596269, n = 7990271, C = 3332110, signature S = 1631240 |

Decrypting each output with the same key gives back the input.

## Notes

- These are classical and textbook ciphers for learning. They are not secure for real data.
- RSA uses small primes and finds d by trial, so keep p and q small (for example 7919 and 1009).
- Hill cipher keys must have a determinant that shares no factor with 26, or the message cannot be decrypted.