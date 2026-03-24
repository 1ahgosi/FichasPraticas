
# PL09 - Ficheiros JSON

import json

# ---------- Exercício 1 ----------

with open("funcionarios.json", "r", encoding="utf-8") as f:
    funcionarios = json.load(f)

print(json.dumps(funcionarios, indent=4, ensure_ascii=False))

print("Salários > 5000")
for f in funcionarios:
    if f["salario"] > 5000:
        print(f["nome"])

for f in funcionarios:
    f["salario"] *= 1.10

funcionarios.append({
    "nome": "Vitor",
    "idade": 25,
    "cargo": "Developer",
    "salario": 5500
})

with open("funcionarios.json", "w", encoding="utf-8") as f:
    json.dump(funcionarios, f, indent=4, ensure_ascii=False)

# ---------- Exercício 2 ----------

def menu_musicas(musicas):
    while True:
        print("""
1. Pesquisar por género
2. Pesquisar por artista
3. Música mais longa
4. Duração acima de X
5. Total de músicas
0. Sair
""")
        op = input("Opção: ")
        if op == "0":
            break

# ---------- Exercício 3 ----------
# Estrutura base para menus de Cliente, Funcionário e Administrador
