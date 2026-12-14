from datetime import date
from time import sleep

ano_nasc = int(input("Digite o ano de nascimento do atleta: "))
ano_atual = date.today().year
idade = ano_atual - ano_nasc

print(10 * "-=-")
print("CATEGORIAS")
print("[MIRIM] Até 9 anos")
print("[INFANTIL] Até 14 anos")
print("[JUNIOR] Até 19 anos")
print("[SÊNIOR] Até 25 anos")
print("[MASTER] Acima de 25 anos")
print(10 * "-=-")


print(f"A idade do atleta é {idade}")

print("PROCESSANDO....")
sleep(1)

if idade <= 9:
    print("CATEGORIA: Mirim")
elif idade <= 14:
    print("CATEGORIA: Infantil")
elif idade <= 19:
    print("CATEGORIA: Junior")
elif idade <= 25:
    print("CATEGORIA: SÊNIOR")
else:
    print("CATEGORIA: Master")
