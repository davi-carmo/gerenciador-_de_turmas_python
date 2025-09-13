import os
"""
print("Digite o nome do banco de dados")
nomeBancoDeDados = input()
arquivo = f"{nomeBancoDeDados}.txt"
"""

def criar_banco_de_dados(nome):
    with open(f"{nome}.txt", "w", encoding='utf-8') as f:
        f = []
        print(f"banco de dados {nome} criado com sucesso")
        return True

