
R1 = [
    [0.2, 0.8, 0.5],
    [0.9, 0.1, 0.7]
]

R2 = [
    [0.5, 0.3],
    [0.7, 0.2],
    [0.4, 0.9]
]

rows_R1 = len(R1)
cols_R2 = len(R2[0])
cols_R1 = len(R1[0])


max_min = []
for i in range(rows_R1):
    row = []
    for k in range(cols_R2):
        values = [min(R1[i][j], R2[j][k]) for j in range(cols_R1)]
        row.append(max(values))
    max_min.append(row)


max_product = []
for i in range(rows_R1):
    row = []
    for k in range(cols_R2):
        values = [R1[i][j] * R2[j][k] for j in range(cols_R1)]
        row.append(max(values))
    max_product.append(row)

# Min–Min Composition
min_min = []
for i in range(rows_R1):
    row = []
    for k in range(cols_R2):
        values = [min(R1[i][j], R2[j][k]) for j in range(cols_R1)]
        row.append(min(values))
    min_min.append(row)


# Max–Max Composition
max_max = []
for i in range(rows_R1):
    row = []
    for k in range(cols_R2):
        values = [max(R1[i][j], R2[j][k]) for j in range(cols_R1)]
        row.append(max(values))
    max_max.append(row)


# Min–Max Composition
min_max = []
for i in range(rows_R1):
    row = []
    for k in range(cols_R2):
        values = [max(R1[i][j], R2[j][k]) for j in range(cols_R1)]
        row.append(min(values))
    min_max.append(row)


print("Fuzzy Relation R1 (X→Y):")
for r in R1:
    print(r)

print("\nFuzzy Relation R2 (Y→Z):")
for r in R2:
    print(r)

print("\nMax–Min Composition (R1 ∘ R2):")
for r in max_min:
    print(r)

print("\nMax–Product Composition (R1 ∘ R2):")
for r in max_product:
    print(r)

print("\nMin–Min Composition (R1 ∘ R2):")
for r in min_min:
    print(r)

print("\nMax–Max Composition (R1 ∘ R2):")
for r in max_max:
    print(r)

print("\nMin–Max Composition (R1 ∘ R2):")
for r in min_max:
    print(r)
