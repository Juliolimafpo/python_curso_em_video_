
pesomax = 0
pesomin = 0


for c in range(0,5):
    peso = float(input('Digite seu peso: '))


    if peso > pesomax:
        pesomax = peso

    if peso > 0 and c == 0:
        pesomin = peso
    elif c > 0 and pesomin > peso:
        pesomin = peso



print(f'O maior peso foi: {pesomax:.2f}')
print(f'O menor peso foi: {pesomin:.2f}')