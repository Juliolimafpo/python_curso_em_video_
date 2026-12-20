

maior = 0 
menor = 0
soma_media = 0 
resp = 'S'
c = 0

while resp == 'S':
    numero = int(input('Digite um valor inteiro: '))
    
    soma_media += numero

    if c == 0:
        maior = numero 
        menor = numero
    else:
        if numero > maior:
            maior = numero
        if  numero < menor:
            menor = numero
    c += 1

    resp = input('Quer continuar [S][N]? ').upper().strip()

print('Voce saiu do programa!!')
media = soma_media / c
print(f'A média entre todos os numeros foi de {media}')
print(f"O maior numero foi {maior}, e o menor foi {menor}")

