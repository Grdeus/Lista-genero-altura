maior = menor = soma = mulheres = homens = 0

for i in range(15):
    altura = float(input("Altura: "))
    genero = input("Gênero (M/F): ").upper()

    maior = max(maior, altura)
    menor = altura if i == 0 else min(menor, altura)

    if genero == "M":
        soma += altura
        homens += 1
    elif genero == "F":
        mulheres += 1

media = soma / homens if homens else 0

print("Maior altura:", maior)
print("Menor altura:", menor)
print("Média masculina:", media)
print("Número de mulheres:", mulheres)