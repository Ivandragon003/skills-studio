# Machine learning e reti neurali: regole ed errori tipici

Per derivate, matrici e probabilità leggi anche il file di matematica che serve.

**Notazione**
- Dichiara forme e dimensioni di ogni matrice, e se i campioni sono righe o colonne: i corsi usano convenzioni diverse.
- Di' rispetto a quali parametri derivi. Non dimenticare i bias.

**Loss e discesa del gradiente**
- Il gradiente è il vettore delle derivate parziali e dà un'informazione. Il Gradient Descent è il metodo che la usa: w ← w - η∇E.
- Il segno meno serve perché il gradiente indica la crescita. Derivata negativa: il peso aumenta. Positiva: diminuisce.
- η è l'ampiezza del passo, non il peso. Troppo grande: oscilla o diverge. Troppo piccolo: è lento.
- L'obiettivo è ridurre l'errore sui dati nuovi, non portare a zero la loss di training.
- Gradiente zero non vuol dire minimo: può essere una sella.
- Batch, mini-batch e online differiscono per quanti campioni usano a ogni aggiornamento. Un'epoca è un passaggio completo sui dati.

**Backpropagation**
- Calcola i gradienti con la regola della catena, riusando i risultati. Non aggiorna i pesi: quello lo fa l'ottimizzatore.
- Ordine: forward salvando i valori intermedi, errore in uscita, propagazione all'indietro, gradienti di pesi e bias.
- Softmax con cross-entropy: ∂L/∂z = p - y, per un campione, con p = softmax(z) e L = -Σ yₖ ln pₖ.
  - Si deriva rispetto ai **logits** z, cioè gli ingressi della softmax. Rispetto alle probabilità è un'altra formula: ∂L/∂pₖ = -yₖ/pₖ.
  - Ipotesi: y è one-hot, cioè 1 sulla classe giusta e 0 altrove. Vale anche per etichette sfumate, purché Σ yₖ = 1: è lì che si usa.
  - Con la media su N campioni, dividi per N.
- Controllo: confronta con la derivata numerica (E(w+ε)-E(w-ε))/(2ε) su una rete minuscola, e verifica che gradiente e parametro abbiano la stessa forma.
- Vanishing gradient: prodotto di molte derivate piccole. Con la sigmoide la derivata è al massimo 1/4. ReLU aiuta, ma un neurone può restare spento.

**Attivazioni e capacità**
- Senza attivazioni non lineari, più strati equivalgono a uno solo.
- Uscita e loss vanno insieme: regressione con uscita lineare e MSE, due classi con sigmoide e cross-entropy binaria, più classi esclusive con softmax e cross-entropy.
- Il teorema di approssimazione universale dice che una rete adatta esiste, non che l'addestramento la trovi.

**Valutazione**
- Training per i pesi, validation per gli iperparametri, test una volta sola alla fine.
- Data leakage: ciò che si **stima dai dati** (media e deviazione, minimo e massimo, selezione delle variabili, bilanciamento) si calcola solo sul training. Una trasformazione fissa o per singolo campione, come dividere i pixel per 255 o la norma L2 di ogni riga, non crea leakage. Se non dice quale normalizzazione ha usato, distingui i casi. Attenzione anche a duplicati, gruppi e ordine temporale.
- Overfitting: training buono, validation peggiore. Underfitting: male entrambi.
- Classi sbilanciate: l'accuracy inganna. Precision = TP/(TP+FP), recall = TP/(TP+FN).
- Un confronto vale solo con stessi dati e stessa procedura, un modello semplice di riferimento e più di un seme casuale.

**CNN**
- Convoluzione standard, con bias, senza dilatazione né gruppi: lato in uscita ⌊(n+2p-k)/s⌋+1, parametri (k·k·canali_in+1)·canali_out, indipendenti dalla dimensione dell'immagine.
- Con dilatazione d e g gruppi: lato ⌊(n+2p-d(k-1)-1)/s⌋+1, pesi k·k·(canali_in/g)·canali_out, più canali_out se c'è il bias.
- La convoluzione è equivariante alla traslazione; il pooling dà solo un'invarianza parziale.

**Autoencoder e VAE**
- Autoencoder lineare con MSE e dati centrati: all'ottimo trova lo stesso sottospazio della PCA, non per forza gli stessi assi.
- VAE: ricostruzione più KL. Il reparameterization trick z=μ+σ·ε permette al gradiente di attraversare il campionamento.

**Attention**
- softmax(QKᵀ/√d_k)V. La softmax è sulle chiavi: per ogni query i pesi sommano a 1. La divisione evita punteggi troppo grandi, che saturano la softmax.
- Senza informazione di posizione la self-attention non conosce l'ordine. Nel decoder serve la maschera sul futuro.

**Figure utili:** curva della loss con i passi, grafo di calcolo per la backpropagation, curve di training e validation, schema a blocchi con le dimensioni sopra ogni freccia.
