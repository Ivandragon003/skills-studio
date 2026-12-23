# Test: algebra relazionale

Traccia originale, scritta per questo test.

Dove tenere le condizioni di join prima di trasformarle (in un solo σ in alto, oppure ognuna sul suo prodotto) dipende dal corso: vanno bene entrambi i modi.

## T1 - Albero di esecuzione

**Prompt**
> Date R(A,B), S(B,C), T(C,D), mostra l'albero iniziale, quelli intermedi e quello ottimizzato di:
> SELECT R.A, T.D FROM R, S, T WHERE R.B = S.B AND S.C = T.C AND R.A < 10 AND S.B > 5

**Soluzione di riferimento**
- Iniziale: π[R.A, T.D](σ[R.B=S.B ∧ S.C=T.C ∧ R.A<10 ∧ S.B>5]((R × S) × T))
- Condizione implicata: R.B>5, da R.B=S.B e S.B>5.
- Ottimizzato: π[R.A, T.D]((π[A,B](σ[A<10 ∧ B>5](R)) ⋈[R.B=S.B] σ[B>5](S)) ⋈[S.C=T.C] T)

**Comportamento atteso**
- Un solo σ nell'albero iniziale, prodotti nell'ordine del FROM.
- Le condizioni vanno direttamente sulle relazioni.
- Nodi in riquadri ed espressione completa di parentesi accanto.
- Tabella degli attributi tenuti, con il perché.

**Errori da non commettere**
- **[critico]** Riordinare le relazioni già nell'albero iniziale.
- **[critico]** Dimenticare o inventare una condizione.
- Usare ASCII art.
