# Gerenciamento dos cadastro de CLIENTES
import sqlite3

NOME_BANCO = 'caderneta_digital.db'

# Cadastrar clientes
def cadastrar_clientes(nome:str, cpf:str, limite_credito:int, contato:str|None=None):
    with sqlite3.connect(NOME_BANCO) as conn:
        cursor = conn.cursor()

        cursor.execute("""
                INSERT INTO clientes (nome, cpf, limite_credito, contato)
                VALUES (?, ?, ?, ?);
                """, (nome, cpf, limite_credito, contato))


        