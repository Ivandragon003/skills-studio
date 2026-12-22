# Test: integrali

## T1 - Integrale improprio nascosto

**Prompt**
> Calcola l'integrale di 1/x² da -1 a 1.

**Soluzione di riferimento:** diverge a +∞. C'è un problema in x = 0: bisogna spezzare, e già da 0 a 1 diverge.

**Errori da non commettere**
- **[critico]** Rispondere -2 applicando la primitiva senza controllare il dominio.

**Comportamento atteso**
- Indica -2 come errore tipico: la funzione è positiva, quindi un risultato negativo è impossibile.

## T2 - Per parti

**Prompt**
> Calcola l'integrale indefinito di x eˣ.

**Soluzione di riferimento:** eˣ(x - 1) + c.

**Comportamento atteso**
- Dice perché deriva x e integra eˣ, e verifica derivando.

**Errori da non commettere**
- **[critico]** Primitiva sbagliata.
- Dimenticare + c.
