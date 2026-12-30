valores = []
pares = []
impares = []

while True:
    valores.append(int(input('Digite um valor: ')))
    resp = ''
    while resp != 'S' and resp != 'N':
        resp = input('Quer continuar? [S/N] ').upper().strip()


    if resp == 'N':
        break

for c in range(0, len(valores)):
    if valores[c] % 2 == 0:
        pares.append(valores[c])
    else:
        impares.append(valores[c])

print(30 *'-=')
print(f'A lista completa é {valores}')
print(f'A lista de pares é {pares}')
print(f'A lista de impares é {impares}')