valores = []


while True:

    n = int(input('Digite um valor: '))

    if n in valores:
        print('Valor Duplicado! Não vou adicionar... ')
    else:
        valores.append(n)
        print('Valor adicionado com sucesso...')

    resp = input('Quer continuar? [S/N]').upper().strip()
    while resp != 'N' and resp != 'S':
        resp = input('Resposta invalida! Apenas [S/N] ').upper().strip()
    if resp == 'N':
        break

print(30*'-=-')
valores.sort()
print(f'Você digitou os valores {valores}')