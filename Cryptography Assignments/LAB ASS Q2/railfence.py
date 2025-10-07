def rail_fence_encrypt_visible(text, rails):
    
    text = text.replace(" ", "")
    
 
    fence = [[' ' for _ in range(len(text))] for _ in range(rails)]
    
    
    rail = 0
    direction = 1  
    for i, char in enumerate(text):
        fence[rail][i] = char
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1  

    
    print("\nRail Fence Pattern:")
    for r in fence:
        print(''.join(r))
    
   
    cipher = ''.join([c for row in fence for c in row if c != ' '])
    return cipher


text = input("Enter text to encrypt (Rail Fence Cipher): ")
rails = int(input("Enter number of rails: "))
encrypted_text = rail_fence_encrypt_visible(text, rails)
print("\nEncrypted Text:", encrypted_text)
