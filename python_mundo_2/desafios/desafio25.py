

numero = int(input('Digite um numero: '))
c = numero
fat = 1
while  c > 0:

   
    
    print(f'{c}',end='')
    if c > 1:
        print(' x ', end='')
    else:
        print(' = ', end='')

    fat = fat * c

    c -= 1

print(fat)

    
    

