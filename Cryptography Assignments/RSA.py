import rsa

# Step 1: Accept username and password
username = input("Enter username: ")
password = input("Enter password: ")

# Step 2: Generate RSA public & private keys
public_key, private_key = rsa.newkeys(512)  # 512-bit key for demonstration

print("\nGenerated RSA Keys:")
print("Public Key:", public_key)
print("Private Key:", private_key)

# Step 3: Convert password to bytes for encryption
password_bytes = password.encode()

# Step 4: Encrypt the password using PUBLIC KEY
encrypted_password = rsa.encrypt(password_bytes, public_key)

print("\nEncrypted Password (Ciphertext):")
print(encrypted_password)

# Step 5: Decrypt the password using PRIVATE KEY (to verify)
decrypted_password = rsa.decrypt(encrypted_password, private_key).decode()

print("\nDecrypted Password (Original):")
print(decrypted_password)
