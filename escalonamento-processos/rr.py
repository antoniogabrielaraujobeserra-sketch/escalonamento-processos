nomes = ["T1", "T2", "T3", "T4"]
ingresso = [5, 15, 10, 0]
duracao = [10, 30, 20, 40]
quantum = 15
troca_contexto = 4
quantidade = len(nomes)

restante = []
termino = []
entrou_na_fila = []
fila = []

for i in range(quantidade):
    restante.append(duracao[i])
    termino.append(0)
    entrou_na_fila.append(False)

for i in range(quantidade):
    if ingresso[i] <= 0:
        fila.append(i)
        entrou_na_fila[i] = True

tempo = 0
concluidas = 0
ultimo = -1

while concluidas < quantidade:

    if len(fila) == 0:
        proxima_chegada = -1

        for i in range(quantidade):
            if entrou_na_fila[i] == False:
                if proxima_chegada == -1:
                    proxima_chegada = ingresso[i]
                else:
                    if ingresso[i] < proxima_chegada:
                        proxima_chegada = ingresso[i]

        tempo = proxima_chegada
        ultimo = -1

        for i in range(quantidade):
            if entrou_na_fila[i] == False and ingresso[i] <= tempo:
                fila.append(i)
                entrou_na_fila[i] = True


    escolhida = fila[0]
    fila = fila[1:]

    if ultimo != -1 and ultimo != escolhida:
        unidade = 0

        while unidade < troca_contexto:
            tempo = tempo + 1
            unidade = unidade + 1

            for i in range(quantidade):
                if entrou_na_fila[i] == False and ingresso[i] <= tempo:
                    fila.append(i)
                    entrou_na_fila[i] = True

    executado = 0

    while executado < quantum and restante[escolhida] > 0:
        tempo = tempo + 1
        restante[escolhida] = restante[escolhida] - 1
        executado = executado + 1

        for i in range(quantidade):
            if entrou_na_fila[i] == False and ingresso[i] <= tempo:
                fila.append(i)
                entrou_na_fila[i] = True

    if restante[escolhida] > 0:
        fila.append(escolhida)
    else:
        termino[escolhida] = tempo
        concluidas = concluidas + 1

    ultimo = escolhida

soma_vida = 0
soma_espera = 0

print("========================================")
print("ROUND ROBIN (RR) - CIRCULAR")
print("Quantum:", quantum)
print("Troca de contexto:", troca_contexto)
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

vida_t2 = termino[1] - ingresso[1]
espera_t2 = vida_t2 - duracao[1]
print("Tempo de espera da T2 no RR:", espera_t2)
