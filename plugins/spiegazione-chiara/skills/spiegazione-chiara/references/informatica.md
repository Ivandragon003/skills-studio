# Informatica: regole tecniche

Contenuto: basi di dati, codice e script, comandi in concatenazione, web. Leggi solo la parte che serve.
Le regole vengono da errori corretti su tracce reali. Per gli argomenti assenti (algoritmi, reti neurali e altri) vale il metodo generale, con il materiale dell'utente.

## Basi di dati

**Albero di esecuzione**
1. Iniziale: π, un solo σ con tutte le condizioni, prodotti nell'ordine del FROM: ((R×S)×T)×V.
2. Ogni condizione va direttamente sulla sua relazione, senza catene di σ. Quelle di join restano in un unico σ in alto.
3. Prodotto più condizione diventa join, dicendo se riordini.
4. Proiezioni anticipate, con tabella relazione / attributi tenuti / perché.
- Ricava le condizioni implicate: da T.D=S.D e S.D<50 segue T.D<50.
- Se due gruppi non hanno condizioni in comune, il × resta: non inventare un join.
- Nodi in riquadri, con accanto l'espressione completa di parentesi e attributi qualificati.

**Costi di accesso**
- Usa la tabella della traccia e il nome esatto dell'operazione. BETWEEN è "ricerca con selezione di intervallo", non "scansione", anche se su heap la formula coincide.
- Per ogni formula di' perché quella. Calcola tutte le alternative con lo stesso modello.
- Conta prima quanti record seleziona il filtro: se sono molti e sparsi, un indice può non convenire.
- Se una formula la ricavi tu, dichiaralo e calcola caso migliore e peggiore.
- Se la query chiede solo attributi presenti nell'indice, può bastare leggere l'indice.

**B-Tree.** Minimo t-1 e massimo 2t-1 chiavi, radice esclusa dal minimo. Una figura per operazione, più lo stato intermedio per divisioni, fusioni e prestiti. Il prestito passa sempre dal padre.

**Hashing estendibile.** Direttorio a sinistra, bucket a destra con frecce, profondità globale e locali, posti liberi tratteggiati. Una divisione può non bastare: ripeti finché le chiavi si separano.
- Bit usati: ricavali dalla figura, guardando se le chiavi di un bucket hanno in comune i primi o gli ultimi bit. Dichiaralo.
- Bucket pieno con profondità locale = globale: raddoppia il direttorio, poi dividi. Locale < globale: dividi solo il bucket.
- Controllo: a un bucket arrivano 2^(globale-locale) frecce.
- Figure: stato finale nella risposta, poi solo gli stati dopo una divisione. Gli inserimenti semplici vanno in tabella. In Mermaid usa `flowchart LR` con nodi semplici, senza `subgraph`.

**Schedule e conflitti**
- Separa per dato e confronta tutte le coppie, anche non vicine: conflitto sì o no / motivo / freccia. La freccia parte da chi esegue prima.
- Poi grafo e ciclo, una freccia alla volta. Numero di frecce e numero di cicli sono cose diverse.
- In tabella metti anche le coppie senza conflitto, con il motivo.
- **Abort.** Se la traccia non nomina la politica, di' quale assumi, metti per prima quella del corso se la conosci e riporta il risultato delle altre in una tabella. Ipotesi da dichiarare: ordine di anzianità, lock tenuti fino alla fine, operazioni di una transazione abortita saltate.

| Politica | Chi chiede è più anziano | Chi chiede è più giovane |
|---|---|---|
| Wait-Die | Aspetta | Abortisce |
| Wound-Wait | Fa abortire chi possiede il lock | Aspetta |
| Vittima nel ciclo | Si abortisce la più giovane del ciclo; ripeti finché restano cicli | |

- Wait-Die e Wound-Wait si seguono operazione per operazione: chi chiede, chi possiede il lock, chi è più anziano. Le transazioni che abortiscono possono non essere quelle del ciclo.

**Verifica:** esegui query iniziale e ottimizzata sugli stessi dati di prova.

## Codice e script

- Algoritmo in parole, versione minima che funziona, poi controlli sull'input. Ogni simbolo del codice finale va spiegato. Mostra come si lancia.
- Esegui: esempio della traccia, casi limite, input errati. Se non puoi, di' che non è stato provato.
- Codice da eseguire a mente: tabella passo / cosa succede / output o valore delle variabili.
- Leggi carattere per carattere: uno spazio o un punto cambiano la risposta. Se il testo estratto da un PDF è dubbio, guarda la pagina.

## Comandi in concatenazione

Per ogni comando: cosa riceve, cosa fa, cosa passa al successivo, con un input d'esempio. Spiega opzioni ed espressioni regolari. Prova riga vuota, nessuna corrispondenza, punteggiatura attaccata, lettere accentate. Separa la versione da esame dalle aggiunte. `awk` conta i caratteri da 1, le variabili Bash da 0.

## Web

- `h1 .f` è un discendente dell'h1, `h1.f` è l'h1 stesso. Per ogni regola CSS: colpisce l'elemento? è `!important`? che specificità ha?
- JavaScript asincrono: separa codice immediato, timer e Promise, nell'ordine in cui stampano.
