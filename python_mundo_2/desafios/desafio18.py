frase = input("Digite uma frase: ").lower().strip().split()
frase = "".join(frase)
inverso = ""

for c in range(len(frase) - 1, -1, -1):
    inverso += frase[c]


if inverso == frase:
    print("É um palindromo ")
else:
    print("Não é um palindromo")
