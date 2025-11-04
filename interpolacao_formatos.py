# Variáveis base
nome = "Noemi"
idade = 25
cidade = "São Paulo"

# -----------------------------
# 1️⃣ Interpolação usando o operador %
# (%s = string, %d = inteiro)
# -----------------------------
print("Olá, meu nome é %s, tenho %d anos e moro em %s." % (nome, idade, cidade))

# -----------------------------
# 2️⃣ Interpolação usando o método format()
# As chaves {} são substituídas pelos valores na ordem passada
# -----------------------------
print("Olá, meu nome é {}, tenho {} anos e moro em {}.".format(nome, idade, cidade))

# Também é possível usar índices ou nomes:
print("Olá, meu nome é {0}, tenho {1} anos e moro em {2}.".format(nome, idade, cidade))
print("Olá, meu nome é {n}, tenho {i} anos e moro em {c}.".format(n=nome, i=idade, c=cidade))

# -----------------------------
# 3️⃣ Interpolação com f-strings (Python 3.6+)
# Permite inserir variáveis diretamente dentro da string com {}
# -----------------------------
print(f"Olá, meu nome é {nome}, tenho {idade} anos e moro em {cidade}.")
