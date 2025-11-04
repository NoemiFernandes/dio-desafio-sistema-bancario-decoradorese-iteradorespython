# Programa que mostra as vogais de um texto até o usuário digitar 'sair'

while True:
    texto = input("Informe um texto (ou digite 'sair' para encerrar): ")
    
    # condição de parada
    if texto.lower() == "sair":
        break

    VOGAIS = "AEIOU"
    encontrou = False  # flag para verificar se há vogais

    for letra in texto:
        if letra.upper() in VOGAIS:
            print(letra, end="")
            encontrou = True  # marcou que achou pelo menos uma vogal
    else:
        # este else pertence ao for: executa quando o loop termina normalmente
        if not encontrou:
            print("Nenhuma vogal encontrada.", end="")

    print()  # adiciona quebra de linha

print("Programa encerrado.")
