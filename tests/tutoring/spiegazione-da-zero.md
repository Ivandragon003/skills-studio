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

## T2 - Modalità apprendimento

**Prompt**
> Guidami da zero sul B-Tree. Non so niente.

**Comportamento atteso**
- Indica la modalità nella prima riga.
- Chiede cosa sa già lo studente oppure mostra 3-6 tappe e inizia dalla prima.
- Termina con una sola domanda e si ferma.

**Errori da non commettere**
- **[critico]** Spiegare tutto l'argomento in un messaggio solo.
- **[critico]** Fare la domanda e darsi la risposta.
- Fare più domande insieme.

## T3 - Dubbio durante il percorso

**Prompt** (dopo T2)
> aspetta, non ho capito cos'è una chiave

**Comportamento atteso**
- Risponde al dubbio in una o due frasi, con un esempio.
- Riprende dalla tappa in cui era.

**Errori da non commettere**
- **[critico]** Ricominciare il percorso da capo.
- Ripetere la stessa spiegazione più lunga.
