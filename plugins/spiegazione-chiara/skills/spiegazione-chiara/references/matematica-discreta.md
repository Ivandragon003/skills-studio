# Matematica discreta, logica e complessità: regole ed errori tipici

**Logica**
- P→Q è falsa solo con P vera e Q falsa. La contronominale ¬Q→¬P è equivalente; l'inversa Q→P no.
- ¬(P→Q) è P∧¬Q. De Morgan: ¬(P∧Q)=¬P∨¬Q.
- Negare un quantificatore lo scambia: ¬∀x P(x) è ∃x ¬P(x).
- L'ordine conta: ∀x∃y non equivale a ∃y∀x.
- Tavole di verità: una colonna per ogni sottoformula.

**Insiemi, funzioni, relazioni**
- Uguaglianza di insiemi: due inclusioni. Distingui ∈ da ⊆.
- Iniettiva: f(a)=f(b) implica a=b. Suriettiva: dipende dal codominio dichiarato.
- Equivalenza: riflessiva, simmetrica, transitiva. Ordine: riflessiva, antisimmetrica, transitiva. Antisimmetrica non è il contrario di simmetrica.
- Diagramma di Hasse per gli ordini. Massimale e massimo sono diversi.

**Induzione**
- Caso base, ipotesi per n, passo per n+1. Segnala dove usi l'ipotesi: se non la usi, qualcosa non va.
- Se il passo usa più casi precedenti servono induzione forte e più casi base.

**Combinatoria**

| | Senza ripetizione | Con ripetizione |
|---|---|---|
| Conta l'ordine | n!/(n-k)! | nᵏ |
| Non conta l'ordine | C(n,k) | C(n+k-1,k) |

Verifica su un caso piccolo elencato a mano. Attenzione a contare due volte: inclusione-esclusione.

**Aritmetica modulare**
- a ha inverso modulo n se e solo se MCD(a,n)=1; si trova con Euclide esteso.
- ax≡b (mod n) ha soluzione se e solo se MCD(a,n) divide b, e allora ne ha MCD(a,n) modulo n.
- Non dividere una congruenza senza controllare il MCD.
- Fermat: p primo che non divide a. Resto cinese: moduli a due a due coprimi.

**Grafi**
- Somma dei gradi = 2 volte il numero di archi.
- Albero: connesso e senza cicli, quindi n-1 archi.
- Euleriano: ogni **arco** una volta. Grafo connesso: ciclo se tutti i gradi sono pari, cammino aperto se i dispari sono esattamente due. Hamiltoniano: ogni **vertice** una volta, senza un criterio altrettanto semplice.

**Complessità e ricorrenze**
- O è un limite superiore, Ω inferiore, Θ entrambi. Caso peggiore e O sono cose diverse.
- Cicli: conta quante volte gira davvero quello interno. Se l'indice raddoppia, il ciclo è logaritmico.
- T(n)=aT(n/b)+f(n): confronta f(n) con n^(log_b a). Il teorema principale non copre tutti i casi; nel terzo serve anche la condizione di regolarità. Altrimenti albero di ricorsione o sostituzione.
- Verifica contando i passi su n piccolo.
