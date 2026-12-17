import os

def limpar_nome(nome_ficheiro):
    return nome_ficheiro.lower().replace(" ", "_")

pasta = "documentos"

for item in os.listdir(pasta):
    if item.endswith(".pdf"):
        novo_nome = limpar_nome(item)
        caminho_antigo = os.path.join(pasta, item)
        caminho_novo = os.path.join(pasta, novo_nome)
        os.rename(caminho_antigo, caminho_novo)
        print("Renomeado:", item, "->", novo_nome)
