# Analisi: regole ed errori tipici

**Limiti**
- Scrivi prima la forma: se non è indeterminata, il limite è immediato.
- De L'Hôpital: solo con 0/0 o ∞/∞, e solo se il limite del rapporto delle derivate esiste. Se non esiste, non si conclude nulla.
- Asintotici: si sostituiscono in prodotti e quozienti. Nelle somme i termini principali possono cancellarsi: usa Taylor fino al primo termine che resta.
- Limite destro e sinistro separati con valori assoluti, frazioni con denominatore nullo e funzioni a tratti.

**Derivate e studio di funzione**
- Derivabile implica continua, non il contrario: |x| in 0.
- f'(x)=0 dà punti stazionari, non per forza massimi o minimi: x³ in 0. Controlla il segno di f' prima e dopo.
- Massimi e minimi assoluti: confronta punti stazionari, punti di non derivabilità ed estremi dell'intervallo.
- Ordine: dominio, simmetrie, intersezioni e segno, limiti e asintoti, f', f'', grafico. Il grafico deve essere coerente con ogni passo.
- Asintoto obliquo: servono m=lim f(x)/x finito e non nullo e q=lim (f(x)-mx) finito.

**Integrali**
- Verifica derivando. Nell'indefinito metti +c.
- Sostituzione: cambia anche dx e, nel definito, gli estremi.
- Per parti: scegli da derivare ciò che si semplifica.
- Integrale definito e area non coincidono se la funzione cambia segno.
- Impropri: spezza in ogni punto problematico. Converge solo se convergono tutti i pezzi. 1/x^p converge a +∞ se p>1, in 0 se p<1.

**Serie**
- Prima controlla che il termine generale tenda a 0: se no, la serie non converge. Se sì, non basta: 1/n diverge.
- Rapporto e radice: se il limite è 1 non decidono.
- Confronto: termini non negativi. Leibniz: segni alterni, termini decrescenti e infinitesimi.
- Serie di potenze: trova il raggio, poi studia gli estremi uno per uno.

**Più variabili**
- Limite: due cammini con valori diversi dimostrano che non esiste; tanti cammini con lo stesso valore non dimostrano che esiste. Serve una maggiorazione indipendente dalla direzione.
- Derivate parziali esistenti non implicano continuità né differenziabilità. Se sono continue, la funzione è differenziabile.
- Derivata parziale: dichiara cosa tieni costante. Il gradiente è il vettore delle parziali e punta dove la funzione cresce di più.
- Punti critici con l'Hessiana in due variabili: det>0 e f_xx>0 minimo; det>0 e f_xx<0 massimo; det<0 sella; det=0 non decide.
- Vincoli: Lagrange, controllando anche i punti dove il gradiente del vincolo si annulla.
- Integrali doppi: disegna il dominio. In polari ricorda il fattore ρ.

**Equazioni differenziali**
- Riconosci il tipo prima di scegliere il metodo.
- Variabili separabili: controlla le soluzioni costanti perse dividendo.
- Lineari: omogenea più particolare. A coefficienti costanti, se il termine noto è polinomio × e^(αx) e α è radice caratteristica di molteplicità m, moltiplica il tentativo per x^m. Con termini in seno e coseno guarda la radice α ± iβ. Esempio: in y''-2y'+y=eˣ la radice 1 è doppia, quindi serve x²eˣ e non xeˣ.
- Imponi le condizioni iniziali alla soluzione completa, non a quella omogenea. Verifica sostituendo.
