# Lê o valor em reais
valor = int(input("Digite o valor em reais: R$"))

# Lista de notas disponíveis
notas = [100, 50, 20, 10, 5, 2, 1]

# Para cada nota, calcula quantas são necessárias
for nota in notas:
    quantidade = valor // nota
    print(f"{quantidade} nota(s) de R${nota},00")
    valor %= nota  # Atualiza o valor restante
