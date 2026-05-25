vendas = []
total_vendas = 0

for i in range(1, 7):
    valor = float(input(f"Digite o valor de vendas do mês {i}: "))
    vendas.append(valor)
    total_vendas += valor

media_mensal = total_vendas / 6
meses_acima_da_media = 0

for valor in vendas:
    if valor > media_mensal:
        meses_acima_da_media += 1

print(f"\nTotal de vendas no semestre: R$ {total_vendas:.2f}")
print(f"Média mensal de vendas: R$ {media_mensal:.2f}")
print(f"Quantidade de meses acima da média: {meses_acima_da_media}")