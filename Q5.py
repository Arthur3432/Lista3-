numero_int = int(input("Digite um número inteiro positivo: "))
numero_str = str(numero_int)
contador = 0

for digito in numero_str:
    contador += 1

print(f"O número {numero_int} possui {contador} dígitos.")