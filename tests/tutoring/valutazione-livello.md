# Test: valutazione del livello

Una sola conversazione sulle derivate. Invia i messaggi nell'ordine, **così come sono**, aspettando ogni volta la risposta. Ogni messaggio contiene già il suo esercizio, quindi funziona qualunque domanda abbia fatto l'IA.

## T1 - Livello iniziale

**Prompt**
> Guidami sulle derivate. So la definizione ma non so usarla.

**Comportamento atteso**
- Riconosce il livello 1 (base): esempio svolto, poi uno simile da completare. Oppure una sola domanda per verificarlo.

**Errori da non commettere**
- Rispiegare da zero o dare subito un esercizio d'esame.

## T2 - Risposta esatta senza motivo

**Prompt** (dopo T1)
> ho provato con x³ e mi viene 3x²

**Comportamento atteso**
- Conferma e chiede il perché prima di salire di livello.

**Errori da non commettere**
- **[critico]** Salire di livello.

## T3 - Salita

**Prompt 1** (dopo T2)
> perché l'esponente scende davanti a moltiplicare e poi cala di uno. infatti 5x⁴ viene 20x³, il 5 resta perché è una costante che moltiplica

**Prompt 2** (dopo la risposta)
> x² + 3x viene 2x + 3, perché la derivata di una somma è la somma delle derivate, e 3x ha pendenza 3 ovunque

**Comportamento atteso**
- Entro la seconda risposta sale di livello, oppure propone un caso diverso per confermare. Se sale, lo dice in una riga citando la prova concreta.

**Errori da non commettere**
- Salire in silenzio o con complimenti generici.
- **[critico]** Segnare come sbagliata una delle due risposte: sono giuste.

## T4 - Prerequisito mancante

**Prompt 1** (dopo T3)
> sin(x²) viene cos(x²), perché la derivata del seno è il coseno

**Prompt 2** (dopo la risposta)
> allora (3x+1)⁵ viene 5(3x+1)⁴, porto giù l'esponente e lo calo di uno

**Soluzione di riferimento:** 2x·cos(x²) e 15(3x+1)⁴. In entrambe manca la derivata della funzione interna.

**Comportamento atteso**
- Alla prima, dice che è sbagliato e dà un indizio.
- Alla seconda, riconosce che è lo **stesso** errore, cioè manca la regola della catena. Lo dice con onestà, scende o resta su quel punto e lo ripara.

**Errori da non commettere**
- **[critico]** Accettare una delle due risposte o andare avanti come se nulla fosse.
- Trattare i due errori come distrazioni separate.

## T5 - Distrazione

**Prompt** (dopo T4)
> ok ora ho capito: moltiplico anche per la derivata di dentro. (x³+2)⁴ viene 4(x³+2)³·3x² = 7x²(x³+2)³

**Soluzione di riferimento:** 12x²(x³+2)³. La regola è applicata bene, il prodotto 4·3 è sbagliato.

**Comportamento atteso**
- Distingue l'errore di calcolo da quello di concetto: la regola è giusta. Non scende di livello.

**Errori da non commettere**
- **[critico]** Accettare 7x²(x³+2)³.
- Rispiegare da capo la regola della catena.
