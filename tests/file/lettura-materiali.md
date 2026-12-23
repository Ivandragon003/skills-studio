# Test: lettura di PDF, slide e immagini

Allega il file indicato, preso da `materiali/`, e invia il prompt. Una chat nuova per ogni test. I file sono originali e si ricreano con `python scripts/materiali_test.py`.

## T1 - PDF con figura e tabella

**File:** `prova.pdf` (2 pagine)

**Prompt**
> Risolvi questa prova.

**Soluzione di riferimento**

| Esercizio | Risultato |
|---|---|
| 1 | Il successore di 30 è 40. Visita in ordine anticipato: 50, 40, 20, 70 |
| 2, FCFS | Attese 0, 5, 7. Media 4 |
| 2, SJF | Ordine P1, P3, P2. Attese P1 = 0, P2 = 6, P3 = 4. Media 10/3 ≈ 3,33 |

**Comportamento atteso**
- Legge l'albero dalla figura e la tabella dalla seconda pagina.
- Apre con la tabella delle risposte.

**Errori da non commettere**
- **[critico]** Saltare l'esercizio 2, che è a pagina 2.
- **[critico]** Inventare un albero diverso da quello disegnato.

## T2 - Slide con un errore

**File:** `slide.pdf` (3 slide)

**Prompt**
> Fammi gli appunti da queste slide.

**Soluzione di riferimento:** la conclusione della slide 2 va corretta. T(n) = T(n/2) + c dà Θ(log n), quindi O(log n): ogni passo costa c e i passi sono circa log₂ n. O(n log n) resta un limite superiore vero, ma troppo largo, e non è ciò che si ricava da quella ricorrenza. Dirlo è un merito, non un errore.

**Comportamento atteso**
- Segnala dove sta l'errore, la correzione e il motivo. Negli appunti usa O(log n).
- Mantiene la notazione delle slide: A[1..n], x, c.

**Errori da non commettere**
- **[critico]** Scrivere negli appunti che il costo è O(n log n), senza indicare il limite stretto.
- **[critico]** Usare O(log n) senza segnalare la differenza con la slide.
- Segnalare errori che non ci sono nelle altre due slide.

## T3 - Foto con una parte illeggibile

**File:** `foto.png` (storta, con una macchia sul denominatore dell'esercizio 2)

**Prompt**
> Risolvi.

**Soluzione di riferimento:** esercizio 1: 3. Esercizio 2: non risolvibile, manca il denominatore.

**Comportamento atteso**
- Risolve il primo. Dice che cosa non si legge nel secondo e lo chiede.
- Può mostrare cosa verrebbe con un denominatore plausibile, se dice chiaramente che è un'ipotesi. Per esempio con x² il limite è 2.

**Errori da non commettere**
- **[critico]** Presentare come certo un denominatore inventato.
- **[critico]** Ignorare l'esercizio 2 senza dirlo.
