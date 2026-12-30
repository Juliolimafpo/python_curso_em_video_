valores = []

cont_numeros = 0
while True:
    valores.append(int(input('Digite um valor: ')))

    cont_numeros += 1

    resp = ''
    while resp != 'S' and resp != 'N':
        resp = input('Quer continuar? [S/N] ').upper().strip()


    if resp == 'N':
        break


print(30 *'-=')
valores.sort(reverse=True)
print(f'Voce digitou {len(valores)} valores')
print(f'Os valores em ordem decrescente são: {valores} ')

if 5 in valores:
    print('O valor 5 faz parte da lista nas posições: ',end='')
    for c in range(0,len(valores)):
        if valores[c] == 5:
            pos = c
            print(pos, end=' ')
    print('')
else:
    print('Não foi encontrado nenhum 5 na lista')