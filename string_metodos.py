# Variável inicial
nome = "NoEmi"

# upper() - deixa todas as letras maiúsculas
print(nome.upper())

# lower() - deixa todas as letras minúsculas
print(nome.lower())

# title() - coloca a primeira letra de cada palavra em maiúscula
print(nome.title())

# strip() - remove espaços em branco no início e no fim da string
nome_com_espacos = "   NoEmi   "
print(nome_com_espacos.strip())

# lstrip() - remove espaços em branco apenas à esquerda
print(nome_com_espacos.lstrip())

# rstrip() - remove espaços em branco apenas à direita
print(nome_com_espacos.rstrip())

# center() - centraliza o texto em um espaço definido, preenchendo com o caractere escolhido
print(nome.center(10, "-"))

# join() - junta os caracteres da string usando o separador escolhido
print("-".join(nome))
