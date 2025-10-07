
A = [0.2, 0.5, 0.8, 1.0]
B = [0.3, 0.6, 0.4, 0.9]


A_comp = [1 - a for a in A]
B_comp = [1 - b for b in B]


union_AB = [max(a, b) for a, b in zip(A, B)]
inter_AB = [min(a, b) for a, b in zip(A, B)]


comp_union = [1 - u for u in union_AB]
comp_inter = [1 - i for i in inter_AB]

# Verify De Morgan's Laws
lhs1 = comp_union                # (A ∪ B)' 
rhs1 = [min(a, b) for a, b in zip(A_comp, B_comp)]  # A' ∩ B'

lhs2 = comp_inter                # (A ∩ B)'
rhs2 = [max(a, b) for a, b in zip(A_comp, B_comp)]  # A' ∪ B'


print("Fuzzy Set A:", A)
print("Fuzzy Set B:", B)
print("Complement of A:", A_comp)
print("Complement of B:", B_comp)
print("\n(1) (A ∪ B)' vs (A' ∩ B'):")
print("LHS:", lhs1)
print("RHS:", rhs1)

print("\n(2) (A ∩ B)' vs (A' ∪ B'):")
print("LHS:", lhs2)
print("RHS:", rhs2)
