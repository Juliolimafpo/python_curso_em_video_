from random import randint
from time import sleep

print(12 * "-=-")
print("Jokenpô")
print("[1] Pedra")
print("[2] Papel")
print("[3] Tesoura")
print(12 * "-=-")

jogador = input("Qual a sua jogada? ").strip()
computador = str(randint(1, 3))


sleep(1)
print("JO")
sleep(1)
print("KEN")
sleep(1)
print("PO!!!!")

if computador == "3":
    print("Computador jogou Tesouraa")
elif computador == "2":
    print("Computador jogou papel")
else:
    print("Computador jogou pedra")

if jogador == "1" and computador == "2":
    print("Computador Ganhou")
elif jogador == "1" and computador == "3":
    print("Jogador Ganhou")
elif jogador == "2" and computador == "3":
    print("Computador Ganhou")
elif jogador == "2" and computador == "1":
    print("Jogador Ganhou")
elif jogador == "3" and computador == "1":
    print("Computador Ganhou")
elif jogador == "3" and computador == "2":
    print("Jogador ganhou")
elif jogador == computador:
    print("Empate")
else:
    print("Opção invalida")
