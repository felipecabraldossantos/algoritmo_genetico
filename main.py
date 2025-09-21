from matplotlib import pyplot as plt
from genetica import *

itens = [
    [4, 10],
    [6, 15],
    [8, 20],
    [12, 40],
    [15, 45],
    [20, 60],
    [25, 80],
    [30, 90],
    [35, 110],
    [40, 120]
]
# peso, valor

limite_peso = 100
tamanho_pop = 150
num_geracoes = 50
qtde_itens = len(itens)

pop = criar_populacao(tamanho_pop, qtde_itens)
evolucao_fitness = [media_populacao(pop, limite_peso, itens)]

for rodada in range(num_geracoes):
    pop = evoluir(pop, limite_peso, itens, tamanho_pop)
    evolucao_fitness.append(media_populacao(pop, limite_peso, itens))

# Informações no terminal
for rodada, valor_fitness in enumerate(evolucao_fitness):
    print("Geração:", rodada, "| Valor médio da mochila:", valor_fitness)

print("\nPeso máximo:", limite_peso, "g\n\nItens disponíveis:")
for idx, elem in enumerate(itens):
    print("Item", idx + 1, ":", elem[0], "g | R$", elem[1])

print("\nExemplos de boas soluções:")
for exemplo in range(5):
    individuo = pop[exemplo]
    peso_total = sum(individuo[k] * itens[k][0] for k in range(len(individuo)))
    valor_total = sum(individuo[k] * itens[k][1] for k in range(len(individuo)))
    print(individuo, "| Peso:", peso_total, "| Valor: R$", valor_total)

# Gráfico
plt.plot(range(len(evolucao_fitness)), evolucao_fitness)
plt.grid(True, zorder=0)
plt.title("Problema da Mochila")
plt.xlabel("Geração")
plt.ylabel("Valor médio da mochila")
plt.show()
