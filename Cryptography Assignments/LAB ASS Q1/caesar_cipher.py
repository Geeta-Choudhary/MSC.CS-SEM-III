
def caesar_cipher(text, key):
    result = ""
    for char in text:
        if char.isalpha():
          
            shift = key % 26
            if char.isupper():
                result += chr((ord(char) - 65 + shift) % 26 + 65)
            else:
                result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result


plaintext = input("Enter text to encrypt (Caesar Cipher): ")
key = int(input("Enter key (number): "))
cipher_text = caesar_cipher(plaintext, key)
print("Encrypted Text:", cipher_text)
