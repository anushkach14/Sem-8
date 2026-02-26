numbers = [45, 12, 78, 34, 23, 89, 10]

# Ascending Order
asc = numbers.copy()

for i in range(len(asc)):
    for j in range(i + 1, len(asc)):
        if asc[i] > asc[j]:
            temp = asc[i]
            asc[i] = asc[j]
            asc[j] = temp

print("Ascending Order:", asc)

# Descending Order
desc = numbers.copy()

for i in range(len(desc)):
    for j in range(i + 1, len(desc)):
        if desc[i] < desc[j]:
            temp = desc[i]
            desc[i] = desc[j]
            desc[j] = temp

print("Descending Order:", desc)
