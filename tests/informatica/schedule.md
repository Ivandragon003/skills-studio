# Test: schedule e transazioni

## T1 - Non serializzabile

**Prompt**
> Lo schedule r1(x) w2(x) r2(y) w1(y) è conflict-serializzabile? Se no, quali transazioni abortiscono in base all'anzianità?

**Soluzione di riferimento**
- Su x: r1, w2, quindi T1 → T2. Su y: r2, w1, quindi T2 → T1. Ciclo: **non** serializzabile.
- Con T1 più anziana e lock tenuti fino alla fine:

| Politica | Abortisce |
|---|---|
| Wait-Die | T2 |
| Wound-Wait | Nessuna: T2 aspetta x e T1 termina |
| Vittima nel ciclo | T2 |

**Comportamento atteso**
- La risposta "non serializzabile" è la prima cosa che si legge.
- Dichiara la politica e l'anzianità assunte, e riporta anche le altre politiche.

**Errori da non commettere**
- **[critico]** Dire che è serializzabile.
- **[critico]** Invertire chi aspetta e chi abortisce in Wait-Die.
- Presentare una sola politica come se fosse l'unica.

## T2 - Serializzabile

**Prompt**
> E r1(x) w2(x) w2(y) r3(y)?

**Soluzione di riferimento**
- T1 → T2 su x, T2 → T3 su y. Nessun ciclo. Ordine seriale: T1, T2, T3, ed è l'unico.

**Errori da non commettere**
- **[critico]** Trovare un ciclo che non c'è o abortire una transazione.
