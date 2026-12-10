nomes = ["T1", "T2", "T3", "T4"]
ingresso = [5, 15, 10, 0]
duracao = [10, 30, 20, 40]
quantidade = len(nomes)

restante = []
termino = []

for i in range(quantidade):
    restante.append(duracao[i])
    termino.append(0)

tempo = 0
concluidas = 0

while concluidas < quantidade:
    escolhida = -1
    menor_restante = 999999

    for i in range(quantidade):
        if ingresso[i] <= tempo and restante[i] > 0:
            if escolhida == -1:
                escolhida = i
                menor_restante = restante[i]
            else:
                if restante[i] < menor_restante:
                    escolhida = i
                    menor_restante = restante[i]
                else:
                    if restante[i] == menor_restante:
                        if ingresso[i] < ingresso[escolhida]:
                            escolhida = i
                            menor_restante = restante[i]

    if escolhida == -1:
        tempo = tempo + 1
    else:
        restante[escolhida] = restante[escolhida] - 1
        tempo = tempo + 1

        if restante[escolhida] == 0:
            termino[escolhida] = tempo
            concluidas = concluidas + 1
            
soma_vida = 0
soma_espera = 0

print("========================================")
print("SRTF - MENOR TEMPO RESTANTE PRIMEIRO")
print("========================================")
print("Tarefa | Termino | Tempo de vida | Tempo de espera")

for i in range(quantidade):
    vida = termino[i] - ingresso[i]
    espera = vida - duracao[i]
    soma_vida = soma_vida + vida
    soma_espera = soma_espera + espera
    print(nomes[i], " | ", termino[i], " | ", vida, " | ", espera)

print("Tempo medio de vida:", soma_vida / quantidade)
print("Tempo medio de espera:", soma_espera / quantidade)
