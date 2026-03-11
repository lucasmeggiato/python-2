pessoa = {
    "nome": "João",
    "idade": 30,
    "cidade": "São Paulo",
    "profissão": "Desenvolvedor"
}

pessoa["email"] = "joao@email.com"
pessoa["idade"] = 31
del pessoa["profissão"]

for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")