n = int(input("Digite o valor de n: "))

# O range começa em n e vai descendo até 1
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end="") # end="" impede que pule linha automaticamente
    print() # Pula linha após imprimir os asteriscos daquela linha