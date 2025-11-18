def columnar_encrypt(text, key):
     # Step 1: Remove spaces
    text = text.replace(" ", "")
    
    # Step 2: Number of columns = length of key
    n = len(key)
    
    # Step 3: Add filler X to make full grid
    while len(text) % n != 0:
        text += 'X' 
    
    
    # Step 4: Create the grid
    grid = [list(text[i:i+n]) for i in range(0, len(text), n)]
    
    # Step 5: Determine column order based on sorted key
    key_order = sorted(list(enumerate(key)), key=lambda x: x[1])
    
    # Step 6: Read columns in key order to get ciphertext
    cipher = ""
    for idx, _ in key_order:
        for row in grid:
            cipher += row[idx]
    
    # Step 7: Display grid to user
    print("\nColumnar Grid:")
    print("Key: ", key)
    for row in grid:
        print(row)
    
    return cipher


text = input("Enter text to encrypt (Columnar Cipher): ")
key = input("Enter key: ")
encrypted_text = columnar_encrypt(text, key)
print("\nEncrypted Text:", encrypted_text)
