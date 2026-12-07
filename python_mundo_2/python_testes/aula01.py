nome = str(input('Qual é o seu nome? ')).capitalize()

if nome == 'Julio':
    print(f'Voce é legal {nome}')
elif nome == 'Nicole' or nome == 'Thamires' or nome == 'Mariane':
    print('Voce é muito legal')
else:
    print('Seu nome é bem normal')

print(f'Tenha um bom dia {nome}')
