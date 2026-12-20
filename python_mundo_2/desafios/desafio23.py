from random import randint


print(10 * '-=-')
print(8 * ' ', 'Adivinhação  ')
print(10 * '-=-')

computador = randint(0,10)

palpites = 0
acertou = False

while acertou == False:
    
    jogador = int(input('Tente adivinhar: '))
        

    if computador == jogador:
        acertou = True
    else:
        if jogador > computador:
            print('Menos.. tente novamente')
        elif jogador < computador:
            print('Mais.. tente Novamente')
    palpites += 1


print(f'Você acertou!!! O numero do computador era {computador}, e voce precisou de {palpites} tentativas.')
