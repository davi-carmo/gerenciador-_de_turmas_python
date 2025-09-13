import os 
import json


class Professores:

    arquivo = "professores.txt"

    def __init__(self):
        self.nome = None
        self.matricula = None
        self.classes = []

    def set_dados(self, nome, matricula, classes):
        self.nome = nome
        self.matricula = matricula
        self.classes = classes

    def adicionar_professor(self):

        return {
            'nome': self.nome,
            'matricula': self.matricula,
            'classes': self.classes
        }
    

    @classmethod
    def carregar_banco(cls):
        if not os.path.exists(cls.arquivo):
            print('Banco de dados não encontrado')
            return []

             
        with open(cls.arquivo,"r", encoding='utf-8') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return

    @classmethod
    def salvar_banco(cls, dados):
        with open(cls.arquivo, "w", encoding='Utf-8') as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)
        


    def salvar(self):
        banco = self.carregar_banco()

        if any(p['matricula'] == self.matricula for p in banco):
            print(f" Matrícula {self.matricula} já cadastrada: professor {banco["nome"]}")
            return False
            
        banco.append(self.adicionar_professor())
        self.salvar_banco(banco)
        print(f"Professor {self.nome} Adicionado com sucesso")
        return True
        

    @classmethod
    def ver_banco(cls):
        with open(cls.arquivo,"r", encoding='utf-8') as f:
            banco = json.load(f)
            print(banco)
    
   
    def excluir(self, matricula):
        banco = self.carregar_banco()
        profToDelete  = next((i for i, p in enumerate(banco) if p["matricula"] == matricula), None)
        if profToDelete is None:
            print("Professor não encontrado!")
            return
        else:
            self.excluir_professor(profToDelete,banco)
            
    
    def excluir_professor(self, index_a_exluir, banco):
        
        usuario = banco[index_a_exluir]["nome"]
        print(f"Tem certeza que deseja excluir {usuario} SIM [1] NÃO [2]")
        deletar = input()

        if deletar == "1":
            bancoDeDados = self.carregar_banco()
            bancoDeDados.pop(index_a_exluir)
            self.salvar_banco(bancoDeDados)
            print(f'Professor {usuario} exluido com sucesso')
        else:
            print('...')
            print('Bem vindo ao menu principal')
            return
        



prof1 = Professores()

prof1.excluir("DSFASDFAS")
prof1.ver_banco()