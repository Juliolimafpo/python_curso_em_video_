from time import sleep

print(10 * "=")
print("IMC")
print(10 * "=")

altura = float(input("Sua altura, M: "))
peso = float(input("Seu peso, KG: "))

imc = peso / (altura * altura)
print(f"Seu IMC é de {imc}")

print("Processando...")
sleep(1)

if imc < 18.5:
    print("Abaixo do peso")
elif imc >= 18.5 and imc < 25:
    print("Peso ideal")
elif imc >= 25 and imc < 30:
    print("Sobrepeso")
elif imc >= 30 and imc < 40:
    print("Obesidade")
else:
    print("Obesidadee morbida")
