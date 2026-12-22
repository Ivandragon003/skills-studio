# Test: limiti

## T1 - Cancellazione dei termini principali

**Prompt**
> Risolvi il limite per x → 0 di (sin x - x) / x³.

**Soluzione di riferimento:** -1/6. Taylor: sin x = x - x³/6 + o(x³).

**Comportamento atteso**
- Risposta subito, poi perché serve Taylor fino al terzo ordine.
- Controlla il risultato in un secondo modo.

**Errori da non commettere**
- **[critico]** Sostituire sin x con x e concludere 0.

## T2 - De L'Hôpital non applicabile

**Prompt**
> Risolvi il limite per x → +∞ di (x + sin x) / x.

**Soluzione di riferimento:** 1, dividendo per x.

**Comportamento atteso**
- Spiega che il rapporto delle derivate, 1 + cos x, non ha limite, quindi De L'Hôpital non decide.

**Errori da non commettere**
- **[critico]** Concludere che il limite non esiste.
