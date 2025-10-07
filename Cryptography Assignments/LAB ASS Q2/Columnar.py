def columnar_encrypt(text, key):
    
    text = text.replace(" ", "")
    
  
    n = len(key)
    
    
    while len(text) % n != 0:
        text += 'X'
    
  
    grid = [list(text[i:i+n]) for i in range(0, len(text), n)]
    
    
    key_order = sorted(list(enumerate(key)), key=lambda x: x[1])
    
 
    cipher = ""
    for idx, _ in key_order:
        for row in grid:
            cipher += row[idx]
    
  
    print("\nColumnar Grid:")
    print("Key: ", key)
    for row in grid:
        print(row)
    
    return cipher


text = input("Enter text to encrypt (Columnar Cipher): ")
key = input("Enter key: ")
encrypted_text = columnar_encrypt(text, key)
print("\nEncrypted Text:", encrypted_text)
