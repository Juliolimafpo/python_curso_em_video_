print('-----------------------')
print('  CADASTRE UMA PESSOA  ')
print('-----------------------')
totmais18 = 0
homens = 0
menorde20 = 0

while True:
    idade = int(input('Idade: '))
    sexo = ' '

    while sexo != 'M' and sexo != 'F':
     sexo = input('Sexo; [M/F] ').upper().strip()

    


    resp = ' '
    while resp != 'S' and resp != 'N':
        resp = input('Quer continuar? [S/N] ').upper().strip()[0]

    

    if idade > 18:
       totmais18 += 1

    if sexo == 'M':
       homens += 1

    if sexo == 'F' and idade < 20:
       menorde20 += 1

    if resp == 'N':
        break

print('==========================')
print('      FIM DO PROGRAMA     ')
print('==========================')

print(f'Total de pessoas com mais de 18 anos: {totmais18}')
print(f'Ao todo temos {homens} homens cadastrados')
print(f'E temos {menorde20} mulheres com menos de 20 anos')
