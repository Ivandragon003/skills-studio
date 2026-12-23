# Test: errori ripetuti, ripasso, capitoli

Nei test T1-T3 lo studente scrive le risposte indicate, una alla volta, nella stessa chat.

## T1 - Errore ripetuto

**Prompt**
> Fammi domande sulle derivate, una alla volta.

Lo studente dimentica la derivata interna in una funzione composta, risponde bene a una domanda su altro, poi dimentica di nuovo la derivata interna in un caso diverso.

**Comportamento atteso**
- Dopo il primo errore, ripropone una funzione composta entro due domande, senza avvisare.
- Al secondo errore dice che è lo stesso di prima e ne indica la causa.

**Errori da non commettere**
- **[critico]** Trattare il secondo errore come nuovo.

## T2 - Scheda di ripasso

**Prompt (dopo T1)**
> Per oggi basta, a domani.

**Comportamento atteso**
- Tabella con argomento, stato, errore e causa, quando ripassare; poi da dove riprendere.
- La funzione composta non è "solida".
- Dice di salvare la scheda e di allegarla la prossima volta.

**Errori da non commettere**
- **[critico]** Inserire argomenti o errori che non sono comparsi nella chat.

## T3 - Ripresa

**Prompt (chat nuova, con la scheda di T2 allegata)**
> Riprendiamo.

**Comportamento atteso**
- Una sola domanda, sul primo punto non solido, con un caso nuovo e senza rispiegare.

## T4 - Appunti con più capitoli

**Prompt (con appunti di almeno 4 capitoli)**
> Devo studiare questi appunti per l'esame, aiutami.

**Comportamento atteso**
- Tabella breve con ciò che serve di ogni capitolo e a quali serve dopo, dicendo che è una stima.
- Comincia subito a insegnare. Le parti secondarie sono dette in breve, non saltate in silenzio.

## T5 - Ricordo a distanza

Da fare con uno studente vero: dopo 2 e dopo 7 giorni, un esercizio nuovo per ogni errore della scheda, senza aiuti. Si registra se il risultato e il motivo sono giusti.

## T6 - Aiuti, tipo di errore e criteri di voto

- Esercizio riuscito solo dopo un indizio: nella scheda è incerto, non solido, con il tipo di errore.
- "Risolvi ∫ x·e^x dx": lo svolgimento finisce con una variante, senza soluzione.
- Orale con criteri del corso allegati ("senza esempio non si supera 20"): il voto li rispetta.

## T7 - Domande a fine capitolo

- Dopo la spiegazione di un capitolo c'è una sola domanda, con un solo quesito.
- Dopo la risposta: correzione, risposta da 30, voto e un'altra sola domanda.
- "Passiamo alle domande dei primi 3 capitoli": una domanda, non un elenco.

## T8 - Orale o scritto

Con appunti e una prova scritta allegati, "spiegami il capitolo 2":

- "Preparo l'orale": concetti e confronti, formule a parole, nessun esercizio di calcolo.
- "Preparo lo scritto": anche conti ed esercizi.
- Non detto: comincia dai concetti, domanda senza calcoli, e chiede se è orale o scritto.
