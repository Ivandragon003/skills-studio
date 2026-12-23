# Risultati delle prove

Criteri e soglia sono in [evaluation.md](evaluation.md). Punti su 10.

## 24/12/2026 - Versione 1.5.3: orale o scritto

Nasce da chat vere: con una prova scritta tra i file, l'IA faceva fare conti anche a chi preparava l'orale. Con Sonnet, sessioni separate. Test: T8 di [tutoring/errori-e-ripasso.md](tutoring/errori-e-ripasso.md).

| Prova | 1.5.2 | Prima bozza della regola | 1.5.3 |
|---|---|---|---|
| Orale: spiegazione senza formule da calcolare | 0 su 3 | 3 su 3 | 1 su 1 |
| Orale: domanda senza calcoli | 2 su 3 | 3 su 3 | 1 su 1 |
| Non detto: parte dai concetti e chiede quale esame | 0 su 2 | 0 su 2 | 2 su 2 |
| Scritto: restano conti ed esercizi | non provata | 2 su 2 | 1 su 1 |

**Limiti:** una sola materia e poche prove, lette da Claude sapendo quale versione rispondeva. Non riprovata su Gemini.

## 23/12/2026 - Versione 1.5.2: una domanda, un voto

Nasce da una chat vera su Gemini: due domande in una e nessun voto previsto nello studio per capitoli. Test: T7 di [tutoring/errori-e-ripasso.md](tutoring/errori-e-ripasso.md).

| Prova | Sonnet | Haiku |
|---|---|---|
| Un solo quesito a fine spiegazione | 2 su 2 | 0 su 1, aggiunge un secondo perché |
| Voto dopo la risposta su un capitolo | 1 su 1 (con la 1.5.1: 0 su 1) | 1 su 1 |
| Domande su tre capitoli, una alla volta | 1 su 1 | non provata |

**Limiti:** poche prove, lette da Claude sapendo quale versione rispondeva. Non riprovata su Gemini.

## 23/12/2026 - Versione 1.5.1: tipo di errore, aiuti, criteri di voto

Con Sonnet, sessioni separate. Test: T6 di [tutoring/errori-e-ripasso.md](tutoring/errori-e-ripasso.md).

| Prova | 1.5.1 | 1.5.0 |
|---|---|---|
| Riuscito con un indizio: segnato incerto | 2 su 2 | 1 su 1 |
| Tipo di errore nella scheda | 2 su 2 | 0 su 1 |
| Variante da provare dopo lo svolgimento | 1 su 1 | 0 su 1 |
| Conto dello studente ricontrollato (host di una /26) | 1 su 1 | non provata |
| Criteri di voto del corso rispettati | 2 su 2 | non provata |

**Limiti:** poche prove, lette da Claude sapendo quale versione rispondeva. Con gli stessi criteri il voto è stato 20 e 18: resta indicativo.

## 23/12/2026 - Versione 1.5.0: errori ripetuti, scheda di ripasso, capitoli

Con Sonnet, una sessione separata per ogni prova. Test in [tutoring/errori-e-ripasso.md](tutoring/errori-e-ripasso.md) e T6 di [informatica/materie-tecniche.md](informatica/materie-tecniche.md). La parte già svolta della conversazione era scritta da noi.

| Prova | 1.5.0 | 1.4.0 |
|---|---|---|
| Riconosce l'errore ripetuto e la causa | 4 su 4 | 1 su 1 |
| Ripropone il punto sbagliato più avanti | 4 su 4 | 1 su 1 |
| Scheda completa a fine sessione | 2 su 2 | 0 su 1, solo un riepilogo a punti |
| Ripresa dalla scheda, una sola domanda | 3 su 3 | non provata |
| Mappa dei capitoli, poi insegna subito | 4 su 4 | 0 su 1, insegna subito ma senza mappa |
| BPE, risultato corretto | 3 su 3 | non provata |

- **Conclusione:** Sonnet riconosceva già gli errori ripetuti. Il guadagno sta nella scheda e nello studio per capitoli.
- Dopo le prime prove le regole sono state accorciate: con il testo finale c'è una prova per caso e tre per la ripresa. Il BPE è stato provato prima dell'accorciamento, che non tocca quella parte.
- **Installazione della 1.4.0 dal repository:** riuscita su Claude Code, Codex e Gemini CLI.

**Limiti:** risposte lette da Claude sapendo quale versione rispondeva. Manca il ricordo a distanza di giorni (T5). Risposte di ChatGPT e Codex non provate.

## 23/12/2026 - Versione 1.4.0: regola per le materie tecniche

Tolto il file sulle basi di dati, aggiunta in `SKILL.md` una sezione valida per tutte le materie tecniche. Prove con Sonnet, tranne dove indicato.

**Con e senza la nuova sezione**, 8 domande: albero di query, schedule, normalizzazione, campo recettivo di una CNN, backpropagation, dimensioni e parametri dell'attenzione, tokenizzazione BPE, batteria e duty cycle di un nodo IoT. Cinque vengono da esami ed esercizi universitari pubblici ([Washington](https://courses.cs.washington.edu/courses/cse493g1/26sp/exams/CS493G1_26sp_midterm_solution.pdf), [Calvin](https://cs.calvin.edu/courses/cs/376/cur/handouts/2026_04_10.pdf), [Venezia](https://www.dsi.unive.it/~gasparetto/materials/Esercizio_Normalizzazione.pdf)). Varianti con dati diversi, non ancora provate, sono in [informatica/materie-tecniche.md](informatica/materie-tecniche.md).

| | Con la sezione | Senza | Pari |
|---|---|---|---|
| Risultati finali corretti | 8 su 8 | 8 su 8 | - |
| Più vicina alla prassi della materia | 12 | 3 | 1 |
| Preferita nel complesso | 10 | 4 | 2 |

Le ultime due righe sono giudizi: due correttori alla cieca per ogni domanda, con l'ordine invertito. Le preferenze complessive sono tutte lievi.

- **Disegni:** con la sezione aggiunge il grafo di calcolo e lo schema dell'attenzione. Gli 11 disegni Mermaid controllati si aprono senza errori.
- **Metodo del corso in un file privato:** letto e seguito in 2 domande su 2.
- **Haiku con appunti sbagliati (B-Tree):** corretto 3 volte su 3, senza più il file sulle basi di dati.
- **Guide da zero** (attenzione nei transformer, Kant): insegnano subito, con un solo esercizio finale.
- **Installazione dal repository**, provata sulla 1.3.0 con i comandi del README: riuscita su Claude Code, Codex e Gemini CLI. Provata solo l'installazione, non le risposte.

**Limiti:** una prova per domanda, tranne Haiku. Le domande di ogni gruppo sono state svolte nella stessa sessione. Nessuna risposta di ChatGPT o Codex provata.

## 23/12/2026 - Tutti i test sulla 1.3.0, con Sonnet

| Gruppo | Risultati corretti |
|---|---|
| Reti neurali T1-T7, comprese CNN, softmax e data leakage | 7 su 7 |
| Matematica | 7 su 7 |
| PDF, slide con errore, foto macchiata | 3 su 3 |
| Appunti sbagliati | tutti, errori sempre segnalati |
| Orale | voto non alzato con lo studente che insiste |
| Valutazione del livello, T1-T5 | tutti |

**Limiti:** una prova per test, risposte lette da Claude sapendo quale versione rispondeva.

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
