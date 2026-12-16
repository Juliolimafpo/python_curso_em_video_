soma_media = 0
maior = 0
velho = ''
menos20 = 0
for c in range(0,4):
    nome = input('Digite seu nome: ').upper().strip()
    idade = int(input('Digite sua idade: '))
    sexo = input('Seu sexo [M][F]: ').upper().strip()

    soma_media += idade


    if sexo == 'M' and idade > maior:
        velho = nome.lower().title()
        maior = idade


    if sexo == 'F' and idade < 20:
        menos20 += 1

media = soma_media / 4

print(f'A media de idade grupo é igual a {media}')
print(f'O homem mais velho é {velho}')
print(f'Mulheres com menos de 20 anos: {menos20} ')