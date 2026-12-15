soma = 0

for c in range(0, 6):
    num = int(input(f"Digite o {c + 1}º valor: "))

    if num % 2 == 0:
        soma += num

print(f"Soma dos numero pares {soma}")
