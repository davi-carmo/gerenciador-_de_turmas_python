import os
from criar_banco import criar_banco_de_dados
boasVindas = "Bem-vindo ao banco de ao sistema de gerenciamento de faculdade"
blocoDeEnfeite = ""


def chamar_linha_de_comando():
    print("Modo CLI iniciado:\n")
    comando = input() 
    entrada = comando.split()

    if len(entrada)==3:
        linha_de_comando(entrada)  
    else:
        print("comando excede o limite de tres comandos")
        chamar_linha_de_comando()

    

def linha_de_comando(entrada: str):
    
    print(entrada)

    if entrada[0] == "create" and entrada[1]=="banco" and entrada[2] is not None:
        criar_banco_de_dados(entrada[2])


chamar_linha_de_comando()

def menu_bem_vindo():

    for i,x in enumerate(boasVindas):
        num = (len(boasVindas)-1)//2
        if i== num:
            
            blocoDeEnfeite = blocoDeEnfeite+"+++++++"
        
        blocoDeEnfeite = blocoDeEnfeite + "-"    

    print(blocoDeEnfeite)
    print(boasVindas)
    print(blocoDeEnfeite)

    print("Bancos de dados disponiveis:")

    bancosDeDados = ["professores", "alunos", "aulas","materias"]

    for x in bancosDeDados:

        if os.path.exists(f"{x}.txt"):
            print(x.capitalize())

print("Rafel praga")

