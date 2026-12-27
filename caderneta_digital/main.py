from caderneta_digital.model.tabelas import criar_tabelas
from caderneta_digital.controller.clientes import cadastrar_cliente
from caderneta_digital.controller.erros import Dadoinvalido, FalhaNaExecucaoDoPrograma, FalhaNoBancoDeDados
import sqlite3

def tabelas():
    try:
        criar_tabelas()
        print("Tabelas do banco de dados criadas com sucesso!")

    except sqlite3.Error as e:
        print(f"[ERRO] Falha interna no banco de dados: {e}")

    except Exception as e:
        print(f"[ERRO] Falha na execução do programa: {e}")


def adicionar_cliente():
    nome = input("Digite nome do cliente: ")
    cpf = input("Digite o CPF do cliente: ")
    limite_credito = input("Digite o limite de crédito: ")
    contato = input("Digite o contato [OPCIONAl]: ")


    try:
        cadastrar_cliente(nome, cpf, limite_credito, contato)
        print(f"Cliente {nome} cadastrado com sucesso!")

    except Dadoinvalido as e:
        print(e)

    except FalhaNoBancoDeDados as e:
        print(e)

    except FalhaNaExecucaoDoPrograma as e:
        print(e)

    


if __name__ == "__main__":
    #tabelas()

    adicionar_cliente()