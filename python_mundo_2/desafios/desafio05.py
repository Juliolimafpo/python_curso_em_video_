nota1 = float(input('Primeira Nota: '))
nota2 = float(input('Segunda Nota: '))

media = (nota1 + nota2) / 2

if media < 5:
    print('Aluno de Reprovado')
elif media >= 5 and media <= 6.9:
    print('Aluno de Recuperação')
else:
    print('Aluno Aprovado')
