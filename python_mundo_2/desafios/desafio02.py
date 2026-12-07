from time import sleep

numero = int(input('Digite um numero inteiro: '))

print(10 * '-=-')
print('Base de conversão')
print('1- Binario')
print('2- Octal')
print('3- Hexadecimal')
print(10 * '-=-')

resp = input('Opção: ')
print('Convertendo...')
sleep(1)
if resp == '1':
    print(f'Conversão em binario: {bin(numero)[2:]}')
elif resp == '2':
    print(f'Conversão Octal: {oct(numero)[2:]}')
elif resp == '3':
    print(f'Conversão em hexadecimal: {hex(numero)[2:]}')
else:
    print('Opção Invalida')
