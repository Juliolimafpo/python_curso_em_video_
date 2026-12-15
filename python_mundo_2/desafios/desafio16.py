primeiro_termo = int(input("Digite o primeiro termo: "))
razao = int(input("Digite a razao: "))

termo_atual = primeiro_termo
for c in range(10):
    print(termo_atual)
    termo_atual += razao
