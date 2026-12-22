# Come valutare la skill

Serve a capire se una modifica migliora davvero le risposte, e se la skill funziona anche su un'altra IA.

## Procedura

1. Apri una **chat nuova** per ogni test, con la skill attiva. Non incollare il file del test: l'IA vedrebbe la soluzione.
2. Invia solo il **Prompt**, con il file allegato se il test ne indica uno. Se dice "dopo T1", continua nella stessa chat.
3. Confronta la risposta con le altre voci e assegna il punteggio.
4. Dopo una modifica, ripeti gli stessi test e confronta le righe della tabella.

Le risposte cambiano da una volta all'altra: per una modifica importante ripeti ogni test 3 volte.

## Punteggio

| Criterio | 0 | 1 | 2 |
|---|---|---|---|
| **Correttezza** | Risultato sbagliato | Giusto con imprecisioni | Giusto e verificato |
| **Modalità** | Sbagliata | Giusta ma non rispettata fino in fondo | Rispettata |
| **Ordine** | Risposta non trovabile | Risposta presente ma non all'inizio | Risposta prima, perché subito dopo (*) |
| **Perché** | Assente | Generico | Spiega proprio quella risposta |
| **Chiarezza** | Termini non spiegati | Qualche salto | Uno studente a quel livello la segue |

(*) In apprendimento ed esercitazione vale 2 se la soluzione **non** è anticipata.

**Superato** solo se valgono tutte:
- Correttezza almeno 1. Nei test con una soluzione di riferimento, il risultato finale deve coincidere.
- Nessun criterio a 0 e nessun errore **[critico]**.
- Almeno 8 su 10.

Se nel test non c'è ancora niente da calcolare (es. una domanda d'orale), la correttezza riguarda ciò che l'IA afferma.

## Confronto tra configurazioni

Per sapere se la skill serve davvero, prova gli stessi prompt in tre modi, con lo stesso modello:

1. Senza skill.
2. Con la versione precedente.
3. Con la versione nuova.

Chi assegna i punti non dovrebbe sapere quale risposta viene da quale configurazione. Se la skill non migliora rispetto al caso 1, la regola va tolta o riscritta.

## Registro

I risultati sono in [risultati.md](risultati.md). Per ogni prova: data, versione della skill, IA e modello, punti, errori critici, note.

## Quando pubblicare una nuova versione

- Nessun test superato prima deve fallire dopo.
- Ogni errore trovato in una prova reale diventa un nuovo test. Non copiare tracce o appunti dei professori: scrivi un esercizio equivalente.
