from encodings import cp850

x = int(input("Entrez une valeur x : "))
y = int(input("Entrez une valeur y : "))
temp = x
x = y
y = temp
print("Après permutation x est égal à", x)
print("Après permutation y est égal à", y)

