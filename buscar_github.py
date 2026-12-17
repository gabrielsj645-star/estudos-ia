import json
import urllib.request

url = "https://api.github.com/users/gabrielsj645-star"
pedido = urllib.request.Request(url, headers={"User-Agent": "estudos-ia"})

with urllib.request.urlopen(pedido) as resposta:
    print("Status:", resposta.status)
    dados = json.loads(resposta.read().decode("utf-8"))

print("Login:", dados["login"])
print("Repositórios públicos:", dados["public_repos"])
print("Seguidores:", dados["followers"])
