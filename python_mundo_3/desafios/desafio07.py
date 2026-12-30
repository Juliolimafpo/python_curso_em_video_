valores = []

for c in range(0,5):
    valores.append(int(input(f'Digite um valor para a posição {c}: ')))


print(30*'-=')
print(f'Voce digitou os valores {valores}')
print(f'O maior valor digitado foi {max(valores)} nas posições: ',end='')
for c in range(0,len(valores)):
    if valores[c] == max(valores):
        print(f'{c}...',end=' ')
print()
print(f'O menor valor digitado foi {min(valores)} nas posições: ', end='')
for c in range(0,len(valores)):
    if valores[c] == min(valores):
            print(f'{c}...',end=' ')   