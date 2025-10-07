def playfair_cipher(text, key):
    
    matrix = []
    key = "".join(dict.fromkeys(key.upper().replace("J", "I")))  # remove duplicates
    for char in key:
        if char not in matrix and char.isalpha():
            matrix.append(char)
    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char not in matrix:
            matrix.append(char)
    matrix = [matrix[i:i+5] for i in range(0, 25, 5)]

  
    text = text.upper().replace("J","I")
    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = ''
        if i+1 < len(text):
            b = text[i+1]
            if a == b:
                b = 'X'
            else:
                i += 1
        else:
            b = 'X'
        pairs.append((a,b))
        i += 1

  
    cipher = ""
    for a,b in pairs:
        row_a, col_a = [(r,c) for r in range(5) for c in range(5) if matrix[r][c]==a][0]
        row_b, col_b = [(r,c) for r in range(5) for c in range(5) if matrix[r][c]==b][0]
        if row_a == row_b:
            cipher += matrix[row_a][(col_a+1)%5] + matrix[row_b][(col_b+1)%5]
        elif col_a == col_b:
            cipher += matrix[(row_a+1)%5][col_a] + matrix[(row_b+1)%5][col_b]
        else:
            cipher += matrix[row_a][col_b] + matrix[row_b][col_a]
    return cipher


text = input("Enter text to encrypt: ")
key = input("Enter key for Playfair cipher: ")
encrypted_text = playfair_cipher(text, key)
print("Encrypted Text:", encrypted_text)
