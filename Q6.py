consumo_total = 0
maior_consumo = 0
produto_mais_consumidor = 0

for i in range(1, 8):
    consumo = float(input(f"Consumo de matéria-prima do Produto {i} (kg): "))
    consumo_total += consumo
    
    if consumo > maior_consumo:
        maior_consumo = consumo
        produto_mais_consumidor = i

print(f"\nConsumo total da fábrica: {consumo_total:.2g} kg")
print(f"O Produto {produto_mais_consumidor} consome mais matéria-prima ({maior_consumo} kg).")