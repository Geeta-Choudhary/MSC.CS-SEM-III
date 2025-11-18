import hashlib
import cryptocode

# Step 1: User input
text = input("Enter text: ")
password = input("Enter encryption password: ")

# Step 2: Hashing using hashlib
md5_digest = hashlib.md5(text.encode()).hexdigest()
sha_digest = hashlib.sha256(text.encode()).hexdigest()

print("\n--- Message Digests ---")
print("MD5 Digest:", md5_digest)
print("SHA-256 Digest:", sha_digest)

# Step 3: Encrypt using cryptocode
encrypted = cryptocode.encrypt(text, password)
print("\nEncrypted Text:", encrypted)

# Step 4: Decrypt
decrypted = cryptocode.decrypt(encrypted, password)
print("Decrypted Text:", decrypted)
