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
> Ho normalizzato tutto il dataset e poi l'ho diviso in training e test. Va bene?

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
