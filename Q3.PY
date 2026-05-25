soma = 0

for i in range(20):
    valor = float(input(f"Digite o {i+1}º valor: "))
    soma += valor

media = soma / 20
print(f"\nA média dos 20 valores é: {media:.2f}")