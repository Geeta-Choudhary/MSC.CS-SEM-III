
A = [0.2, 0.5, 0.7, 1.0]
B = [0.3, 0.6, 0.4, 0.9]


union = [max(a, b) for a, b in zip(A, B)]


intersection = [min(a, b) for a, b in zip(A, B)]


complement_A = [1 - a for a in A]
complement_B = [1 - b for b in B]

# Fuzzy Difference A - B = min(A, 1 - B)
difference_A_B = [min(a, 1 - b) for a, b in zip(A, B)]

# Fuzzy Difference B - A = min(B, 1 - A)
difference_B_A = [min(b, 1 - a) for a, b in zip(A, B)]


algebraic_sum = [a + b - (a * b) for a, b in zip(A, B)]


algebraic_product = [a * b for a, b in zip(A, B)]

cartesian_product = [[min(a, b) for b in B] for a in A]

print("Fuzzy Set A:", A)
print("Fuzzy Set B:", B)
print("Union:", union)
print("Intersection:", intersection)
print("Complement of A:", complement_A)
print("Complement of B:", complement_B)
print("Algebraic Sum:", algebraic_sum)
print("Algebraic Product:", algebraic_product)
print("Cartesian Product:")
for row in cartesian_product:
    print(row)
