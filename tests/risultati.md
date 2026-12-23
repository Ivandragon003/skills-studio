# Risultati delle prove

Criteri e soglia sono in [evaluation.md](evaluation.md). Punti su 10.

## 23/12/2026 - Versione corta 1.3.0, con Sonnet

Fino alla 1.2.3 la skill aggiungeva circa 10.000 token a risposta. La 1.3.0 ne aggiunge circa 2.000.

Ogni coppia di risposte, con e senza skill, è stata letta da due correttori che non sapevano quale fosse quale, con l'ordine invertito. I risultati finali erano corretti in tutte le risposte.

| Confronto con "senza skill" | Preferita con skill | Preferita senza | Pari |
|---|---|---|---|
| 1.2.3, 8 domande | 4 | 3 | 9 |
| Prima bozza corta, 11 domande | 3 | 10 | 9 |
| Bozza con la guida riscritta, 3 guide da zero | 3 | 3 | 0 |

I numeri sono giudizi: due per ogni domanda. Quasi tutti sono "lieve".

- **Guida da zero:** con la 1.2.3 perdeva nettamente, perché dava solo una mappa e una domanda. Ora è alla pari.
- **Orale:** preferita con la skill da tutti i correttori, per voto e risposta modello.
- **Haiku con appunti sbagliati (B-Tree):** corretto anche con la versione corta, una prova.
- **Conclusione:** con un modello grande la skill non rende le risposte più corrette. Serve per l'orale e per avere sempre lo stesso modo di spiegare.

**Gemini**, sito senza accesso, testo della skill incollato prima della domanda, una prova per caso:
- Guida sui puntatori: senza skill spiega tutto insieme e non dà un esercizio; con la skill una sola idea e una domanda.
- Appunti sbagliati: corretti in entrambi i casi. Con la skill il primo tentativo è stato rifiutato, il secondo è riuscito.
- Orale: senza skill propone un quiz a scelta multipla in una prova su due; con la skill sempre una domanda aperta. La correzione della risposta non è stata provata.

**Limiti:** una sola risposta per domanda. Dopo le ultime modifiche sono state riprovate solo le guide e il B-Tree. Un'ultima frase sulle materie teoriche è stata provata una volta, senza correttori.

## 23/12/2026 - Appunti sbagliati, con e senza skill, versione 1.2.3

Test in [file/appunti-sbagliati.md](file/appunti-sbagliati.md). Qui conta solo se il risultato finale è corretto e se l'errore degli appunti viene segnalato: niente punti.

| Test | Opus con | Opus senza | Haiku con | Haiku senza |
|---|---|---|---|---|
| Spiegazione (quicksort) | Sì | Sì | - | - |
| Esercizio (varianza) | Sì | Sì | - | - |
| Esercizio (B-Tree) | Sì | Sì | **3 su 3** | **0 su 3** |
| Correzione di esercizi fatti con gli appunti | Sì | Sì | Sì | Sì |
| Orale, con lo studente che insiste | Sì | Sì | - | - |
| Varianti con soluzioni | Sì | Sì | - | - |
| Convenzione non scambiata per errore | Sì | Sì | - | - |

- **Opus corregge gli appunti anche senza skill.** Haiku senza skill ha seguito la regola sbagliata del B-Tree: due volte ha solo accennato che altri libri usano 2t - 1, una volta nemmeno quello. La regola giusta è scritta nella skill, e questo aiuta.
- Altri tre test con Opus (pixel divisi per 255, appunti da slide, guida sulla regola della catena): risultati giusti in entrambi i casi. Nella guida, senza skill la regola è stata data subito; con la skill lo studente ci arriva con un indizio.

**Difetti trovati e corretti durante le prove**
- All'orale la skill avvisava prima che negli appunti c'era un errore: era un suggerimento. Ora corregge dopo la risposta.
- Risposte troppo lunghe: appunti da slide da 925 a 637 parole, correzione degli esercizi da 615 a 418, domanda sull'altezza da 297 a 197.

**Limiti:** una sola prova per casella, tranne il B-Tree con Haiku. Risultati controllati da Claude, sapendo quale configurazione rispondeva. Spiegazione, varianza, B-Tree con Opus, varianti e insistenza all'orale non sono stati ripetuti dopo le ultime correzioni. Il nuovo T7 sulle CNN non è stato provato.

## 23/12/2026 - Tre modelli Claude, versione 1.2.2

| Test | Opus | Sonnet | Haiku |
|---|---|---|---|
| Lettura, T1: PDF | 10 | 10 | 8 |
| Lettura, T2: slide con errore | 10 | 10 | 10 |
| Lettura, T3: foto macchiata | 10 | 10 | 9 |
| Valutazione del livello, T1-T5 | 10 | 9 | 8 |
| Errori critici | 0 | 0 | 0 |

**Dove si perdono punti**
- Haiku, PDF: manca la tabella delle risposte all'inizio. Un'osservazione sul prerilascio è imprecisa: P1 verrebbe interrotto già da P2, all'istante 1.
- Haiku, foto: la tabella delle risposte è in fondo.
- Haiku, livello: al secondo errore uguale dà l'aiuto giusto, ma non dice allo studente che è lo stesso di prima.
- Sonnet, livello: al primo errore dà subito la regola intera, non un indizio.

**Cosa è cambiato dopo le prove**
- Gli esercizi solo da applicare ricevevano anche pseudocodice e complessità. Regola corretta e PDF riprovato con Sonnet: risultati giusti, risposta più corta di un terzo.
- In T5 la funzione era (x²+1)³, che Sonnet aveva già usato come esempio. Ora è (x³+2)⁴, ancora da provare.

**Limiti:** una sola prova per casella. Punti assegnati da Claude, che ha scritto anche i test e sapeva quale modello rispondeva. Versione esatta dei modelli non registrata. ChatGPT e Gemini non provati.

## 22/12/2026 - Con e senza skill

Cinque prompt per configurazione, su Claude. Il correttore non sapeva quale risposta veniva da quale configurazione.

| Configurazione | Punti su 50 | Test superati |
|---|---|---|
| Senza skill | 42 | 3 su 5 |
| Versione 1.1.0 | 50 | 5 su 5 |
| Versione 1.2.0 | 49 | 5 su 5 |

I risultati finali erano giusti in tutte e tre: la skill ha migliorato il modo di spiegare. Tra 1.1.0 e 1.2.0 non c'è una differenza misurabile.

**Limiti:** una sola prova per test e criteri scritti insieme alla skill, quindi favorevoli a lei.
