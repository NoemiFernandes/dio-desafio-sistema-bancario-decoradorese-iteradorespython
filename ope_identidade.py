idade_pessoa1 = 25
idade_pessoa2 = 25
idade_pessoa3 = idade_pessoa1

print(idade_pessoa1 is idade_pessoa2)      # Verifica se são o mesmo objeto na memória
print(idade_pessoa1 is idade_pessoa3)      # True, pois é a mesma referência
print(idade_pessoa1 is not idade_pessoa2)  # False, pois são o mesmo valor e identidade
