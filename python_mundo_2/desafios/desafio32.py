
 
while True:
    n = int(input('Quer ver a tabuada de qual valor? '))
    if n < 0:
        break

    print(20 * '-')
    for c in range(1,11):
        mult = n * c
        print(f'{n} x {c} = {mult}')
        c += 1
    
    print(20 * '-')

print(20 * '-')
print('PROGRAMA TABUADA ENCERRADO. Volte Sempre!')  