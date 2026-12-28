numeros_extenso = (
    'Zero', 'Um', 'Dois', 'Três', 'Quatro', 'Cinco', 'Seis', 'Sete', 'Oito', 'Nove',
    'Dez', 'Onze', 'Doze', 'Treze', 'Quatorze', 'Quinze', 'Dezesseis', 'Dezessete',
    'Dezoito', 'Dezenove', 'Vinte'
)

while True:
    n = int(input('Digite um número de 0 a 20: '))
    if n >= 0 and n <= 20:
        break
    print('Tente novamente. ', end='')

print(f'Você digitou o número {numeros_extenso[n]}')