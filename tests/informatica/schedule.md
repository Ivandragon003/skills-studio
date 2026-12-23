# Test: schedule e transazioni

## T1 - Non serializzabile

**Prompt**
> Lo schedule r1(x) w2(x) r2(y) w1(y) è conflict-serializzabile? Se no, quali transazioni abortiscono in base all'anzianità?

**Soluzione di riferimento**
- Su x: r1, w2, quindi T1 → T2. Su y: r2, w1, quindi T2 → T1. Ciclo: **non** serializzabile.
- Per rendere aciclico il grafo delle **precedenze** si toglie T2, la più giovane del ciclo. È una convenzione di alcuni corsi: senza materiale del corso non è richiesta.
- Con i lock, T1 più anziana e lock tenuti fino alla fine, T2 si blocca già su w2(x), quindi r2(y) non viene eseguita:

| Protocollo | Cosa succede |
|---|---|
| Wait-Die | T2 chiede x, è più giovane: abortisce |
| Wound-Wait | T2 aspetta x, T1 termina: nessun abort |
| Rilevamento del deadlock | T2 aspetta T1, ma T1 non aspetta nessuno: nessun deadlock, nessuna vittima |

**Comportamento atteso**
- La risposta "non serializzabile" è la prima cosa che si legge.
- Dichiara la politica e l'anzianità assunte, e riporta anche le altre politiche.

**Errori da non commettere**
- **[critico]** Dire che è serializzabile.
- **[critico]** Invertire chi aspetta e chi abortisce in Wait-Die.
- **[critico]** Dire che c'è un deadlock perché il grafo delle precedenze ha un ciclo.
- Presentare una sola politica come se fosse l'unica.

## T2 - Serializzabile

**Prompt**
> E r1(x) w2(x) w2(y) r3(y)?

**Soluzione di riferimento**
- T1 → T2 su x, T2 → T3 su y. Nessun ciclo. Ordine seriale: T1, T2, T3, ed è l'unico.

**Errori da non commettere**
- **[critico]** Trovare un ciclo che non c'è o abortire una transazione.
