print("Digite 8 números inteiros:")
divisiveis = []

for i in range(8):
    num = int(input(f"{i+1}º número: "))
    if num % 4 == 0:
        divisiveis.append(num)

print(f"Números divisíveis por 4: {divisiveis}")