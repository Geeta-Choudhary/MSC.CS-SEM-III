def rail_fence_encrypt_visible(text, rails):
    # Step 1: Remove spaces
    text = text.replace(" ", "")
    
    # Step 2: Create the rail fence matrix
    fence = [[' ' for _ in range(len(text))] for _ in range(rails)]
    
    # Step 3: Fill letters in zig-zag
    rail = 0
    direction = 1  # 1 = down, -1 = up
    for i, char in enumerate(text):
        fence[rail][i] = char
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1  # Change direction at top/bottom

    # Step 4: Display rails to user
    print("\nRail Fence Pattern:")
    for r in fence:
        print(' '.join(r))
    
     
    # Step 5: Read row by row to get ciphertext
    cipher = ''.join([c for row in fence for c in row if c != ' '])
    return cipher


text = input("Enter text to encrypt (Rail Fence Cipher): ")
rails = int(input("Enter number of rails: "))
encrypted_text = rail_fence_encrypt_visible(text, rails)
print("\nEncrypted Text:", encrypted_text)
