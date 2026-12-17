# for c in range(1, 10):
#     print(c)
# print('FIM')

# resp = 'S'
# while resp == 'S':
#     n = input('Digite um valor: ')
#     resp = input('Quer continuar [S][N]').upper()
# print('FIM')

n = 1
cont_par = cont_impar = 0

while n != 0:
    n = int(input('Digite um valor: '))
    if n != 0:
        if n % 2 == 0:
            cont_par += 1
        else:
            cont_impar +=1


print(f'Voce digitou {cont_impar} numeros impares e {cont_par} Numeros par')