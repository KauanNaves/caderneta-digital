import sqlite3

import caderneta_digital.model.clientes_db as clientes_db
import caderneta_digital.controller.erros as erros


def cadastrar_cliente(nome, cpf, limite_credito, contato=None):
    try:
        # Validar dados
        if not isinstance(nome, str) or len(nome) < 2:
            raise erros.Dadoinvalido("Nome inválido!")
        nome = nome.strip()

        if not isinstance(cpf, str) or len(cpf) < 11:
            raise erros.Dadoinvalido("CPF inválido!")
        cpf = cpf.replace("-", "").replace(".", "").strip()

        try:
            limite_credito = limite_credito.replace(",", "").replace(".", "")            
            limite_credito = int(limite_credito)
        except ValueError:
            raise erros.Dadoinvalido("Limite de crédito inválido!")
        
        if limite_credito < 0:
            raise erros.Dadoinvalido("Limite de crédito inválido!")



        if not contato is None:
            if not isinstance(contato, str):
                raise erros.Dadoinvalido("Contato inválido!")

            contato = contato.strip().replace(" ", "")

        clientes_db.cadastrar_clientes(nome, cpf, limite_credito, contato)
    
    except sqlite3.Error as e:
        raise erros.FalhaNoBancoDeDados(e)

    except Exception as e:
        raise erros.FalhaNaExecucaoDoPrograma(e)      

