def limpar_nome(nome_ficheiro):
    return nome_ficheiro.lower().replace(" ", "_")

ficheiros = ["Edital 01.pdf", "Foto Evento.jpg", "Contrato 2026.pdf"]

for item in ficheiros:
    if item.endswith(".pdf"):
        novo_nome = limpar_nome(item)
        print("Pronto:", novo_nome)

