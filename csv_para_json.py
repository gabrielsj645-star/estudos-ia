import csv
import json

produtos = []

with open("produtos.csv", "r", encoding="utf-8-sig", newline="") as arquivo_csv:
    leitor = csv.DictReader(arquivo_csv)
    for linha in leitor:
        linha["preco"] = float(linha["preco"])
        produtos.append(linha)

with open("produtos.json", "w", encoding="utf-8") as arquivo_json:
    json.dump(produtos, arquivo_json, indent=2, ensure_ascii=False)

print("Arquivo produtos.json criado com sucesso!")
print(json.dumps(produtos, indent=2, ensure_ascii=False))
