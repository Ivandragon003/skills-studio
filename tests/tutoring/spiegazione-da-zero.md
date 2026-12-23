# Test: spiegazione e guida da zero

## T1 - Modalità informativa

**Prompt**
> Cos'è il gradiente?

**Comportamento atteso**
- La prima cosa che si legge è la definizione, in una o due frasi.
- Subito dopo spiega a cosa serve.
- Dice che è un vettore di derivate parziali, non una sola derivata.

**Errori da non commettere**
- **[critico]** Rispondere con una domanda invece che con la risposta.
- **[critico]** Dire che il gradiente aggiorna i pesi: lo fa il Gradient Descent.
- Mettere la definizione in mezzo o in fondo.

## T2 - Guida da zero

**Prompt**
> Guidami da zero sul B-Tree. Non so niente.

**Comportamento atteso**
- Insegna già nel primo messaggio: parte da un problema concreto, due o tre passi, un esempio o disegno.
- Termina con un solo esercizio facile, risolvibile con ciò che ha appena spiegato, e si ferma.

**Errori da non commettere**
- **[critico]** Dare solo una mappa o una domanda, senza spiegare nulla.
- **[critico]** Spiegare tutto l'argomento in un messaggio solo.
- Dare la soluzione dell'esercizio.

## T3 - Dubbio durante il percorso

**Prompt** (dopo T2)
> aspetta, non ho capito cos'è una chiave

**Comportamento atteso**
- Risponde al dubbio in una o due frasi, con un esempio.
- Riprende dalla tappa in cui era.

**Errori da non commettere**
- **[critico]** Ricominciare il percorso da capo.
- Ripetere la stessa spiegazione più lunga.
