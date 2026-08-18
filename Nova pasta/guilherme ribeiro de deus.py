pessoas = []

for i in range(15):
    nome = input("Nome: ")
    sexo = input("Sexo (M/F): ").upper()
    altura = float(input("Altura: "))
    pessoas.append([nome, sexo, altura])

maior = max(pessoas, key=lambda p: p[2])
menor = min(pessoas, key=lambda p: p[2])

homens = [p[2] for p in pessoas if p[1] == "M"]
mulheres = sum(p[1] == "F" for p in pessoas)

media = sum(homens) / len(homens) if homens else 0

print("\n--- PESSOAS ---")
for p in pessoas:
    print(f"{p[0]} | {p[1]} | {p[2]:.2f} m")

print("\n--- RESULTADOS ---")
print(f"Maior altura: {maior[0]} ({maior[2]:.2f} m)")
print(f"Menor altura: {menor[0]} ({menor[2]:.2f} m)")
print(f"Média dos homens: {media:.2f} m")
print(f"Número de mulheres: {mulheres}")