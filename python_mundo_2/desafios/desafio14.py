print(6 * "-=-")
print("     Tabuada  ")
print(6 * "-=-")

numero = int(input("Digite o numero para descobrir a tabuada: "))

for c in range(0, 11):
    tabu = numero * c
    print(f"{numero} x {c} = {tabu}  ")
