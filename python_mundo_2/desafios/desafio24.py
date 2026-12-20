from time import sleep


num1 = int(input('Digite primeiro valor: '))
num2 = int(input('Digite segundo valor: '))
    
resp = 0

while resp != 5:
    sleep(1)
    print('''
    [1] Somar
    [2] Multiplicar
    [3] Maior
    [4] Novos numeros
    [5] Sair do programa
    ''')
        
    resp = int(input('Opção: '))
    if resp == 1:
       soma =  num1 + num2
       print(f'{num1} + {num2} = {soma}')
     
    elif resp == 2:
        mult = num1 * num2
        print(f'{num1} x {num2} = {mult}')

    elif resp == 3:
        if num1 > num2:
            print(f'Numero {num1} maior')
        elif num2 > num1:
            print(f'Numero {num2} maior')
        else:
            print('Numeros iguais')
    elif resp == 4:
        num1 = int(input('Digite primeiro valor: '))
        num2 = int(input('Digite segundo valor: '))
    elif resp > 5:
            print('Opção invadida, tente novamente')

    
    

print('Você saiu do programa')
