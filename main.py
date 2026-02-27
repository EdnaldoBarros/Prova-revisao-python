# Dicionário para armazenar os alunos
alunos = {}

# Quantidade de alunos
quantidade = int(input("Quantos alunos deseja cadastrar? "))

for i in range(quantidade):
    nome = input(f"\nNome do aluno {i+1}: ")
    
    notas = []
    for j in range(3):
        nota = float(input(f"Digite a nota {j+1}: "))
        notas.append(nota)
    
    alunos[nome] = notas

print("\n=== RESULTADO FINAL ===")

for nome, notas in alunos.items():
    media = sum(notas) / len(notas)
    
    print(f"\nAluno: {nome}")
    print(f"Notas: {notas}")
    print(f"Média: {media:.2f}")
    
    if media >= 7:
        print("Status: Aprovado")
    else:
        print("Status: Reprovado")