# Probabilità e statistica: regole ed errori tipici

**Impostare**
- Definisci gli eventi con lettere e scrivi cosa è dato e cosa si chiede, prima delle formule.
- Decidi: conta l'ordine? C'è reimmissione? Gli esiti sono equiprobabili? Casi favorevoli su possibili vale solo se lo sono.
- "Almeno uno": conviene 1-P(nessuno).

**Eventi**
- Incompatibili e indipendenti sono cose diverse: due eventi incompatibili con probabilità positiva non sono mai indipendenti.
- P(A∪B)=P(A)+P(B)-P(A∩B).
- P(A|B) e P(B|A) in generale sono diverse; con probabilità non nulle coincidono solo se P(A)=P(B) o se P(A∩B)=0. Per passare da una all'altra serve Bayes; il denominatore viene dalla probabilità totale.
- Disegna l'albero o la tabella: su 1.000 casi l'idea si vede meglio.

**Variabili aleatorie**
- Discrete: somma. Continue: integrale, e la densità può superare 1 ma non è una probabilità.
- E[X+Y]=E[X]+E[Y] sempre. Var(X+Y)=Var(X)+Var(Y) se non correlate; altrimenti aggiungi 2Cov(X,Y).
- Var(aX+b)=a²Var(X). La deviazione standard è la radice della varianza: controlla quale delle due è data in N(μ,σ²).
- Indipendenti implica covarianza nulla, non il contrario.

| Distribuzione | Quando |
|---|---|
| Binomiale | Numero di successi in n prove indipendenti con la stessa p |
| Geometrica | Attesa del primo successo; dichiara se conti la prova del successo |
| Ipergeometrica | Estrazioni senza reimmissione |
| Poisson | Conteggi in un intervallo, eventi indipendenti a tasso costante |
| Esponenziale | Tempo di attesa a tasso costante, senza memoria |
| Normale | Misure, somme e medie di molte variabili |

- Standardizza con Z=(X-μ)/σ e disegna l'area. Per la media campionaria usa σ/√n.
- Teorema del limite centrale: riguarda somme e medie, non i singoli dati.

**Statistica**
- Di' se lavori sulla popolazione o su un campione. Varianza campionaria corretta: divisore n-1.
- Media sensibile ai valori estremi, mediana molto meno.
- Media con σ nota: Z. Con σ ignota e dati normali: t con n-1 gradi di libertà.
- Intervallo al 95%: è il metodo che contiene il valore vero nel 95% dei campioni, non una probabilità del 95% sul singolo intervallo già calcolato.
- Test: H₀, H₁, livello α, statistica, zona di rifiuto o p-value, decisione, conclusione in parole. Scegli una o due code dalla domanda, non dai dati.
- p-value: probabilità, se H₀ è vera, di dati almeno così estremi. Non è la probabilità che H₀ sia vera.
- "Non rifiuto H₀" non vuol dire "H₀ è vera".
- Primo tipo: rifiuto H₀ vera. Secondo tipo: non rifiuto H₀ falsa.
- Correlazione non è causa e misura solo il legame lineare. R² è la quota di variabilità spiegata.
- Massima verosimiglianza: scrivi L, passa al logaritmo, deriva, controlla che sia un massimo e gli estremi del parametro.
