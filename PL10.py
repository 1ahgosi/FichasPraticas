
# PL10 - Sistema de Vendas Online (JSON)

import json
from datetime import datetime

def carregar(f):
    try:
        with open(f, "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return []

def guardar(f, dados):
    with open(f, "w", encoding="utf-8") as file:
        json.dump(dados, file, indent=4, ensure_ascii=False)

logins = carregar("logins.json")
produtos = carregar("produtos.json")
vendas = carregar("vendas.json")

def login():
    user = input("Username: ")
    pw = input("Password: ")
    for l in logins:
        if l["user"] == user and l["pass"] == pw:
            return l
    return None

def menu_cliente():
    print("Menu Cliente")

def menu_admin():
    print("Menu Administrador")

def main():
    while True:
        print("1. Login\n0. Sair")
        op = input("Opção: ")
        if op == "1":
            u = login()
            if u:
                if u["tipo"] == "ADMIN":
                    menu_admin()
                else:
                    menu_cliente()
        else:
            break

main()
