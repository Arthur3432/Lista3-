n = int(input("Digite um número inteiro: "))

print(f"Múltiplos de {n} de 1 a 10:")
for i in range(1, 11):
    resultado = n * i
    print(f"{n} x {i} = {resultado}")