# Definição da função sacar com o parâmetro 'valor'
def sacar(valor):
    # Regra: dentro de uma função, o corpo deve ser indentado (4 espaços)
    saldo = 500

    # Estrutura condicional
    if saldo >= valor:
        # Regra: o bloco dentro do if também deve ser indentado (4 espaços adicionais)
        print("valor sacado!")  # Esta linha pertence ao bloco do if

# Fora da função, o código volta ao início da linha (sem indentação)
sacar(100)
