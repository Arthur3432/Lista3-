soma = 0
maior = 0
menor = 0

for i in range(5):
    num = float(input(f"Digite o {i+1}º número: "))
    soma += num
    
    if i == 0:  # Na primeira repetição, o primeiro número é tanto o maior quanto o menor
        maior = num
        menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num

media = soma / 5

print(f"\nMaior número: {maior}")
print(f"Menor número: {menor}")
print(f"Média aritmética: {media:.2f}")