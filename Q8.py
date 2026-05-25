n = input("Digite um número inteiro: ")
d = input("Digite o dígito que deseja contar (0-9): ")
contador = 0

for char in n:
    if char == d:
        contador += 1

print(f"O dígito {d} aparece {contador} vezes no número {n}.")