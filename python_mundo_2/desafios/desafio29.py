

parada = True
soma = 0
c = 0
while parada:

    num = int(input('Digite um numero: '))
    soma += num
    c += 1
    resp = input('Quer parar? digite 999, caso contrario digite qualquer coisa: ')
    if resp == '999':
        parada = False
    

print(f'Foram digitados {c} numeros e a soma deles foi {soma}')
