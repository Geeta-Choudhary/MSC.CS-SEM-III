def diffie_hellman(p, g):
   
    a = int(input("Enter private key for Alice: "))
    b = int(input("Enter private key for Bob: "))

    # Compute public keys
    A = pow(g, a, p)
    B = pow(g, b, p)
    print(f"Alice's public key: {A}")
    print(f"Bob's public key: {B}")

 
    secret_alice = pow(B, a, p)
    secret_bob = pow(A, b, p)
    print(f"Shared secret (Alice): {secret_alice}")
    print(f"Shared secret (Bob): {secret_bob}")

p = int(input("Enter prime number p: "))
g = int(input("Enter base g: "))
diffie_hellman(p, g)
