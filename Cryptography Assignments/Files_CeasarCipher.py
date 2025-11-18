import os

# Simple Caesar Cipher function
def caesar_encrypt(text, key):
    result = ""
    for ch in text:
        if ch.isalpha():
            shift = key % 26
            if ch.isupper():
                result += chr((ord(ch) - 65 + shift) % 26 + 65)
            else:
                result += chr((ord(ch) - 97 + shift) % 26 + 97)
        else:
            result += ch
    return result


# -----------------------------
# MAIN PROGRAM
# -----------------------------

source = input("Enter source filename: ")
dest = input("Enter destination filename: ")
key = int(input("Enter key: "))

# 1. Check if source file exists
if not os.path.exists(source):
    print("Source file not found. Creating a new file...")
    data = input("Enter text to store in source file: ")
    with open(source, "w") as sf:
        sf.write(data)

# 2. Check if destination exists
if os.path.exists(dest):
    ans = input("Destination file exists. Overwrite? (yes/no): ")
    if ans.lower() != "yes":
        print("Exiting program.")
        exit()

# 3. Read source file
with open(source, "r") as sf:
    text = sf.read()

# 4. Encrypt the content
encrypted = caesar_encrypt(text, key)

# 5. Write into destination file
with open(dest, "w") as df:
    df.write(encrypted)

print("Encryption done! Encrypted file saved as:", dest)
