# ESCALONAMENTO DE PROCESSOS — 1ª AVALIAÇÃO

**Aluno:** Antonio Gabriel de Araujo Beserra  
**Instituição:** [Instituto Federal do Piauí (IFPI)](https://ifpi.edu.br/)  
**Disciplina:** Sistemas Operacionais

---

## Objetivo

Implementação em Python de três políticas de escalonamento de processos solicitadas na 1ª avaliação.

## Algoritmos implementados

1. **SRTF** — Menor Tempo Restante Primeiro (preemptivo).
2. **Prioridade Preemptiva** — A tarefa de maior prioridade numérica é selecionada primeiro.
3. **Round Robin (RR)** — Escalonamento circular com quantum de 15 u.t. e troca de contexto de 4 u.t.

## Dados utilizados

| Tarefa | Ingresso | Duração | Prioridade |
|---|---:|---:|---:|
| T1 | 5 | 10 | 4 |
| T2 | 15 | 30 | 2 |
| T3 | 10 | 20 | 1 |
| T4 | 0 | 40 | 3 |

## Como executar

É necessário ter Python 3 instalado. Abra o terminal na pasta dos arquivos e execute cada algoritmo separadamente:

```bash
python srtf.py
python prioridadePreemptiva.py
python rr.py
```

No Windows, também pode ser necessário utilizar `py` no lugar de `python`.

## Resultados obtidos

| Política | Tempo médio de vida | Tempo médio de espera |
|---|---:|---:|
| SRTF | 46,25 u.t. | 21,25 u.t. |
| Prioridade preemptiva | 53,75 u.t. | 28,75 u.t. |
| Round Robin | 84,00 u.t. | 59,00 u.t. |

No RR, o tempo de espera da tarefa T2 é 69 u.t.

## Estruturas utilizadas

Os programas utilizam variáveis, operações sequenciais, condicionais, laços de repetição e listas. Não utilizam classes, dicionários, funções definidas pelo usuário ou bibliotecas externas.

---

**Instituto Federal do Piauí — IFPI**  
**Trabalho acadêmico — Sistemas Operacionais**
