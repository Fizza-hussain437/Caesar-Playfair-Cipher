"""
Project : Caesar and Playfair Cipher

Author  : Fizza Hussain

Description:
This project implements two classical cryptographic algorithms:
1. Caesar Cipher
2. Playfair Cipher

Language : Python 3
"""
import string

# Caesar Cipher
def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    for char in text:
        if char.isalpha():
            shift_value = shift if mode == 'encrypt' else -shift
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift_value) % 26 + base)
        else:
            result += char
    return result

# Playfair Cipher
def generate_playfair_matrix(key):
    key = key.upper().replace('J', 'I')
    matrix = []
    used = set()

    for char in key + string.ascii_uppercase:
        if char not in used and char != 'J':
            matrix.append(char)
            used.add(char)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def playfair_encrypt(text, matrix):
    text = text.upper().replace('J', 'I').replace(' ', '')
    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'X'
        if a == b:
            pairs.append((a, 'X'))
            i += 1
        else:
            pairs.append((a, b))
            i += 2
    result = ""
    for a, b in pairs:
        ra, ca = [(r, row.index(a)) for r, row in enumerate(matrix) if a in row][0]
        rb, cb = [(r, row.index(b)) for r, row in enumerate(matrix) if b in row][0]
        if ra == rb:
            result += matrix[ra][(ca+1)%5] + matrix[rb][(cb+1)%5]
        elif ca == cb:
            result += matrix[(ra+1)%5][ca] + matrix[(rb+1)%5][cb]
        else:
            result += matrix[ra][cb] + matrix[rb][ca]
    return result

def playfair_decrypt(text, matrix):
    result = ""
    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]
        ra, ca = [(r, row.index(a)) for r, row in enumerate(matrix) if a in row][0]
        rb, cb = [(r, row.index(b)) for r, row in enumerate(matrix) if b in row][0]
        if ra == rb:
            result += matrix[ra][(ca-1)%5] + matrix[rb][(cb-1)%5]
        elif ca == cb:
            result += matrix[(ra-1)%5][ca] + matrix[(rb-1)%5][cb]
        else:
            result += matrix[ra][cb] + matrix[rb][ca]
    return result

# Main Program
print("Classical Cipher Tool")
choice = input("Choose Cipher (Caesar/Playfair): ").lower()

if choice == 'caesar':
    msg = input("Enter message: ")
    shift = int(input("Enter shift: "))
    mode = input("Encrypt or Decrypt? ").lower()
    print("Result:", caesar_cipher(msg, shift, mode))

elif choice == 'playfair':
    key = input("Enter key: ")
    matrix = generate_playfair_matrix(key)
    print("Playfair Matrix:")
    for row in matrix:
        print(row)
    mode = input("Encrypt or Decrypt? ").lower()
    text = input("Enter message: ")
    if mode == 'encrypt':
        print("Result:", playfair_encrypt(text, matrix))
    else:
        print("Result:", playfair_decrypt(text, matrix))
else:
    print("Invalid choice.")
    if __name__ == "__main__":
    main()
