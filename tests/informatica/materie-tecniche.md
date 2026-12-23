# Test: materie tecniche

Verificano la sezione "Materie tecniche e scientifiche": prassi della disciplina, disegni, controllo del risultato.

## T1 - Campo recettivo

**Prompt**
> Una rete riceve immagini 64×64×3. Ogni blocco è: convoluzione 3×3 (stride 1, padding 1), ReLU, max pooling 2×2 con stride 2. Qual è il minimo numero di blocchi perché il campo recettivo sia grande almeno quanto l'immagine? Che dimensione spaziale resta?

**Soluzione di riferimento:** r = 3·2^N - 2, cioè 4, 10, 22, 46, 94. Minimo **N = 5**, con uscita **2×2**.

**Errori da non commettere**
- **[critico]** Sommare sempre lo stesso incremento, senza raddoppiare il passo dopo ogni pooling.

## T2 - Backpropagation

**Prompt**
> f = σ(Wx + b), L = (f - y)², con x = 2, W = 0, b = 0, y = 1. Calcola ∂L/∂W e ∂L/∂b.

**Soluzione di riferimento:** f = 1/2, ∂L/∂f = -1, σ' = 1/4. Quindi **∂L/∂W = -1/2** e **∂L/∂b = -1/4**.

**Comportamento atteso**
- Mostra il grafo di calcolo o la catena delle derivate, un passo per volta.

## T3 - Attenzione

**Prompt**
> Un modello ha dimensione 512 e 8 teste con query, key e value di dimensione 64. In ingresso 20 token, senza bias. Dimensioni di Q, K, V, dei pesi e dell'uscita di una testa? Parametri di tutto il blocco?

**Soluzione di riferimento:** Q, K, V 20×64; pesi 20×20; uscita 20×64, riportata a 20×512. Parametri 4·512² = **1.048.576**.

**Errori da non commettere**
- **[critico]** Dimenticare la matrice di uscita.
- **[critico]** Dare 64×64 come dimensione dei pesi.

## T4 - Normalizzazione

**Prompt**
> R(A,B,C,D) con A→BC, B→C, AB→C. Trova le chiavi, una copertura minimale e una decomposizione in terza forma normale.

**Soluzione di riferimento:** chiave **AD**. Copertura **A→B, B→C**. Decomposizione **(A,B), (B,C), (A,D)**.

**Errori da non commettere**
- **[critico]** Dimenticare la relazione che contiene la chiave.

## T5 - Nodo IoT

**Prompt**
> Un nodo IoT assorbe 40 mA per 2 secondi quando misura e trasmette, poi dorme a 10 µA. Fa un ciclo ogni 10 minuti e ha una batteria da 2400 mAh. Quanto dura la batteria? E se trasmette con un time on air di 1,2 s e il duty cycle massimo è 1%, quanto deve aspettare tra due trasmissioni?

**Soluzione di riferimento:** corrente media 0,1433 mA, circa **16.750 ore**, cioè 698 giorni. Attesa **118,8 s**, periodo 120 s.

**Errori da non commettere**
- **[critico]** Sbagliare la conversione tra µA e mA.

## T6 - Tokenizzazione BPE

**Prompt**
> Addestro un tokenizzatore BPE su un testo che contiene la parola "lala" 5 volte e la parola "lo" 3 volte, parole separate, partendo dai singoli caratteri e senza simbolo di fine parola. Faccio 2 fusioni. Quali sono e come viene diviso "lalo"?

**Soluzione di riferimento:** l+a → la (10 volte), la+la → lala (5 volte). "lalo" diventa **la, l, o**.

**Errori da non commettere**
- **[critico]** Fondere l+o perché "lo" era nel testo.
