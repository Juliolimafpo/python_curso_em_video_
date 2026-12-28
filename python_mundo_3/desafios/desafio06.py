palavras = (
    'aprender',
    'programar',
    'linguagem',
    'python',
    'curso',
    'video',
    'leitor',
    'bolsa',
    'futuro',
    'java',
    'praticar',
    'trabalhar',
)

for palavra in palavras:
    print(f'Na palavra {palavra.upper()} temos: ', end='')
    for letra in palavra:
        if letra.lower() in 'aeiou':
            print(letra, end=' ')
    print()