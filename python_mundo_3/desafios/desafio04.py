
valores = (int(input('Digite um numero: ')),int(input('Digite outro numero: ')),int(input('Digite mais um numero: ')),int(input('Digite o ultimo numero: ')))

cont_nove = 0
cont_tres = 0
print(f'Voce digitou os valores {valores}')

for pos, c in enumerate(valores):
    if c == 9:
        cont_nove += 1

    if c == 3 and cont_tres == 0:
        cont_tres = pos + 1
    
print(f'O valor 9 apareceu {cont_nove} vezes')
if cont_tres > 0:
    print(f'O valor 3 apareceu na {cont_tres}º posição')
else:
    print(f'O valor 3 não foi digitado em nenhuma posição')

print(f'Os valores pares digitados foram:',end=' ')

for c in valores:
        if c % 2 == 0:
            print(c,end=' ')

print('')