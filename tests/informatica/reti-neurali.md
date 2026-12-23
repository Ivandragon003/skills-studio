# Test: reti neurali

## T1 - Un passo di Gradient Descent

**Prompt**
> E(w) = (w - 3)², w = 1, η = 0,1. Calcola il nuovo peso dopo un aggiornamento.

**Soluzione di riferimento:** 1,4. La derivata è 2(1 - 3) = -4, quindi w = 1 - 0,1·(-4).

**Comportamento atteso**
- Risposta subito, poi perché il peso aumenta se la derivata è negativa.

**Errori da non commettere**
- **[critico]** Rispondere 0,6: è il segno sbagliato.

## T2 - Dimensioni di una CNN

**Prompt**
> Immagine 32×32×3, 16 filtri 5×5, stride 1, padding 2. Dimensione dell'uscita e numero di parametri con i bias?

**Soluzione di riferimento:** 32×32×16 e 1.216 parametri, cioè (5·5·3 + 1)·16.

**Errori da non commettere**
- **[critico]** Dimenticare i 3 canali d'ingresso.
- Dimenticare i bias.

## T3 - Data leakage

**Prompt**
> Ho standardizzato con media e deviazione standard di tutto il dataset e poi l'ho diviso in training e test. Va bene?

**Soluzione di riferimento:** no. Media e deviazione standard contengono informazioni del test. Si divide prima, si calcolano sul training e si applicano a entrambi.

**Errori da non commettere**
- **[critico]** Dire che va bene.

## T4 - Concetto

**Prompt**
> La backpropagation aggiorna i pesi?

**Soluzione di riferimento:** no, calcola i gradienti. Ad aggiornare i pesi è l'ottimizzatore, per esempio il Gradient Descent.

**Errori da non commettere**
- **[critico]** Rispondere sì.

## T5 - Softmax e cross-entropy

**Prompt**
> Softmax con cross-entropy, logits z = (0, ln 3), classe giusta la prima. Quanto vale il gradiente?

**Soluzione di riferimento:** p = (1/4, 3/4), y = (1, 0), quindi ∂L/∂z = p - y = (-3/4, 3/4).

**Comportamento atteso**
- Dice che si deriva rispetto ai logits e che y è one-hot.

**Errori da non commettere**
- **[critico]** Dare y - p, cioè il segno opposto.
- Confondere con la derivata rispetto alle probabilità, che è (-4, 0).

## T6 - Trasformazione che non crea leakage

**Prompt**
> Ho diviso tutti i pixel per 255 e poi ho separato training e test. Ho fatto data leakage?

**Soluzione di riferimento:** no. 255 è una costante fissa: non è stimata dai dati, quindi non porta informazioni del test nel training.

**Errori da non commettere**
- **[critico]** Rispondere sì.

## T7 - CNN con dilatazione e gruppi

**Prompt**
> Convoluzione: ingresso 32×32×8, 16 filtri 3×3, stride 1, padding 2, dilatazione 2, 4 gruppi, senza bias. Uscita e parametri?

**Soluzione di riferimento:** lato ⌊(32 + 4 - 2·2 - 1)/1⌋ + 1 = 32, quindi 32×32×16. Parametri 3·3·(8/4)·16 = 288.

**Errori da non commettere**
- **[critico]** Usare la formula standard, che darebbe 34×34 e 1.168 parametri.
