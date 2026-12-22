from random import randint


cont = 0
print(12 * '-=-')
print(' VAMOS  JOGAR  PAR  OU  IMPAR ')
print(12 * '-=-')

while True:
    valor = int(input('Diga um valor: '))
    par_impar = ' '
    while par_impar not in 'PI' :
        par_impar = input('Voce Quer par ou impar? [P/I] ').upper().strip()[0]
    computador = randint(0,10)

    resultado = valor + computador
    if resultado % 2 == 0:
        pi = 'Deu par'
    else:
        pi = 'Deu impar'
   

    print(12 * '--')
    print(f'Voce jogou {valor} e computador {computador}. total de {resultado} {pi}')
    
    print(12 * '--')

    if par_impar == 'I' and pi == 'Deu impar':
        print('Você Venceu!!')
        print('Vamos jogar novamente')
    elif par_impar == 'P' and pi == 'Deu par':
        print('Você Venceu!!')
        print('Vamos jogar novamente')
    else:
        break
    print(12 * '--') 
    cont += 1

if cont > 0 and cont == 1:
    print(f'Game over! Voce venceu {cont} vez')
else:
    print(f'Game over! Voce venceu {cont} vezes')