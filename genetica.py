from random import getrandbits, randint, random

def criar_individuo(qtde_itens):
    return [getrandbits(1) for _ in range(qtde_itens)]

def criar_populacao(qtde_individuos, qtde_itens):
    return [criar_individuo(qtde_itens) for _ in range(qtde_individuos)]

def avaliar(ind, limite_peso, itens):
    peso_acumulado, valor_acumulado = 0, 0
    for idx, gene in enumerate(ind):
        peso_acumulado += (ind[idx] * itens[idx][0])
        valor_acumulado += (ind[idx] * itens[idx][1])

    if (limite_peso - peso_acumulado) < 0:
        return -1  # penaliza se ultrapassar o limite de peso
    return valor_acumulado

def media_populacao(pop, limite_peso, itens):
    soma_valores = sum(avaliar(cromo, limite_peso, itens) 
                       for cromo in pop if avaliar(cromo, limite_peso, itens) >= 0)
    return soma_valores / (len(pop) * 1.0)

def selecionar_pais(candidatos):
    def roleta(fitness_total, ignorar_idx=-1):
        acumulado, alvo = 0, random()

        if ignorar_idx != -1:
            fitness_total -= valores[0][ignorar_idx]

        for idx, valor_fit in enumerate(valores[0]):
            if idx == ignorar_idx:
                continue
            acumulado += valor_fit
            if (acumulado / fitness_total) >= alvo:
                return idx

    valores = list(zip(*candidatos))
    fitness_total = sum(valores[0])

    idx_pai = roleta(fitness_total)
    idx_mae = roleta(fitness_total, idx_pai)

    return valores[1][idx_pai], valores[1][idx_mae]

def evoluir(pop, limite_peso, itens, tamanho_pop, taxa_mutacao=0.05):

    candidatos = [ind for ind in pop if avaliar(ind, limite_peso, itens) >= 0]

    # Se nao houver indivíduos validos, recria população
    if not candidatos:
        candidatos = criar_populacao(tamanho_pop, len(itens))
        candidatos = [ind for ind in candidatos if avaliar(ind, limite_peso, itens) >= 0]

    # Avaliação dos candidatos
    avaliados = [[avaliar(ind, limite_peso, itens), ind] for ind in candidatos]
    avaliados.sort(reverse=True)

    
    nova_pop = [] #crossover
    while len(nova_pop) < tamanho_pop:
        pai, mae = selecionar_pais(avaliados)
        ponto_corte = len(pai) // 2
        filho = pai[:ponto_corte] + mae[ponto_corte:]
        nova_pop.append(filho)

    for cromossomo in nova_pop: #mutação
        if taxa_mutacao > random():
            pos = randint(0, len(cromossomo) - 1)
            cromossomo[pos] = 1 - cromossomo[pos]

    return nova_pop
