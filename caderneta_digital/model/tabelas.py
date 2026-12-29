import sqlite3

# Nome do banco
NOME_BANCO = '../caderneta_digital.db'


def tabela_clientes():
    with sqlite3.connect(NOME_BANCO) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL CHECK (length(nome) > 2),
                cpf TEXT NOT NULL CHECK (length(cpf) = 11),
                limite_credito INTEGER NOT NULL CHECK (limite_credito >= 0),
                contato TEXT)
            STRICT;
            """)


def tabela_compras():
    with sqlite3.connect(NOME_BANCO) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS compras (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto TEXT NOT NULL CHECK (length(produto) > 2),
                valor INTEGER NOT NULL CHECK (valor >= 0),
                id_cliente INTEGER NOT NULL,
                paga INTEGER NOT NULL DEFAULT 0 CHECK (paga IN (0, 1)),
                data TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (id_cliente) REFERENCES clientes(id)
                ) 
            STRICT;
            """)


def tabela_pagamentos():
    with sqlite3.connect(NOME_BANCO) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS pagamentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                valor INTEGER NOT NULL CHECK (valor >=0),
                id_compra INTEGER NOT NULL,
                data TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (id_compra) REFERENCES compras(id)
                )
            STRICT;
            """)


def criar_tabelas():
    tabela_clientes()
    tabela_compras()
    tabela_pagamentos()

    