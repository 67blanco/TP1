import time

n = int(input("Entrez une valeur :"))
for i in range(n, -1, -1):
    print(i)
    time.sleep(1)
print("Comptaroboure fini")