# Fuzzy sets (you can change values)
A = [0.2, 0.7, 0.9]
B = [0.5, 0.1]

# Fuzzy relations R = A × B and T = B × A
R = [[min(a, b) for b in B] for a in A]
T = [[min(b, a) for a in A] for b in B]

# Union & Intersection of relations R and T
Union = [[max(R[i][j], T[j][i]) for j in range(len(B))] for i in range(len(A))]
Intersection = [[min(R[i][j], T[j][i]) for j in range(len(B))] for i in range(len(A))]

print("Fuzzy Relation R (A x B):", R)
print("Fuzzy Relation T (B x A):", T)
print("Union:", Union)
print("Intersection:", Intersection)
