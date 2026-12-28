from random import randint

numeros = (randint(1,10), randint(1,10),randint(1,10),randint(1,10),randint(1,10))


maior = 0
menor = 0
print(f'Os valores sorteados foram:',end=' ')
for c in range(0,len(numeros)):
    print(numeros[c],end=' ')
    if c == 0:
        maior = numeros[c]
        menor = numeros[c]
    else:
        if numeros[c] > maior:
            maior = numeros[c]
        elif numeros[c] < menor:
            menor = numeros[c]


print(f'\nO maior valor é {maior}')
print(f'O menor valor é {menor}')