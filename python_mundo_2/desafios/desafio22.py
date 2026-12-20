


sexo = input('Digite seu sexo [M][F]: ').strip().upper()

while sexo != 'M' and sexo != 'F':
    sexo = input('Digite o sexo certo [M][F]: ').strip().upper()

print('Sexo registrado com sucesso')