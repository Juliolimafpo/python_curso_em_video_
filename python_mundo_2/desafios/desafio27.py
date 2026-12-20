primeiro_termo = int(input('Digite o primeiro termo: '))
r = int(input('Digite a razao: '))


termo = primeiro_termo
c= 0
fim = 10
resp = 1

while resp != 0:
    while c < fim:

        print(termo, end=' ')
        termo += r
        

        c = c +1
    print("")
    resp = int(input('Quantos mais termos voce quer imprimir? '))
    fim = c + resp

print(f'Foram exibidos {c} termos')