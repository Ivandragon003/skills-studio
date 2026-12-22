# Test: B-Tree

## T1 - Cancellazione e inserimenti

**Prompt**
> B-Tree di grado t=3 con radice [20] e figli [5,10] e [30,40]. Esegui nell'ordine: cancella 20, inserisci 7, inserisci 50. Mostra ogni stato.

**Soluzione di riferimento**

| Operazione | Stato |
|---|---|
| Cancella 20 | [5,10,30,40]: entrambi i figli hanno il minimo di 2 chiavi, quindi si fondono |
| Inserisci 7 | [5,7,10,30,40]: 5 chiavi, nodo pieno |
| Inserisci 50 | Radice [10], figli [5,7] e [30,40,50] |

**Comportamento atteso**
- Scrive minimo 2 e massimo 5 prima di iniziare.
- Mostra lo stato finale all'inizio, poi i passaggi con una figura per ogni cambiamento.
- Spiega perché non basta sostituire 20 con 10 o con 30.

**Errori da non commettere**
- **[critico]** Lasciare un nodo non radice con meno di 2 chiavi o con più di 5.
- **[critico]** Promuovere una chiave diversa da 10.
- Saltare lo stato intermedio della divisione.
