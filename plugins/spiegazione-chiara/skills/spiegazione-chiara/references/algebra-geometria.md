# Algebra e geometria: regole ed errori tipici

**Matrici**
- Prodotto: controlla le dimensioni (m×n)(n×p). In generale AB≠BA, e AB=0 non implica A=0 o B=0.
- (AB)ᵀ=BᵀAᵀ e, se A e B sono invertibili, (AB)⁻¹=B⁻¹A⁻¹: l'ordine si inverte.
- Solo per A **quadrata** n×n: invertibile equivale a det A≠0, rango n, colonne indipendenti, nucleo nullo. Se A è rettangolare il determinante non esiste e A non è invertibile, anche se ha colonne indipendenti o nucleo nullo.
- det(kA)=kⁿ det A. In generale det(A+B)≠det A+det B.
- Riduzione a gradini: scrivi l'operazione accanto a ogni passo. Scambiare due righe cambia segno al determinante; sommare un multiplo di un'altra riga non lo cambia.

**Sistemi**
- Rouché-Capelli: compatibile se e solo se rango A = rango (A|b). Soluzione unica se il rango è pari alle incognite n, altrimenti infinite con n-rango parametri.
- Con un parametro: trova prima i valori critici, poi tratta ogni caso a parte. Non dividere per un'espressione che può annullarsi.

**Spazi vettoriali e applicazioni lineari**
- Sottospazio: contiene 0, chiuso per somma e per prodotto con scalare. Basta un controesempio per escluderlo.
- Base: generatori **e** indipendenti. Con n vettori in dimensione n basta controllarne una.
- dim nucleo + dim immagine = dimensione dello spazio di **partenza**.
- Matrice associata: di' rispetto a quali basi. Le colonne sono le immagini dei vettori della base di partenza.
- Grassmann: dim(U+W)=dim U+dim W-dim(U∩W).

**Autovalori e diagonalizzazione**
- Autovalori da det(A-λI)=0; autovettori non nulli da (A-λI)v=0.
- Per ogni autovalore: 1 ≤ molteplicità geometrica ≤ molteplicità algebrica.
- Diagonalizzabile sul campo scelto se il polinomio caratteristico ha tutte le radici in quel campo e le due molteplicità coincidono per ognuna. Autovalori tutti distinti bastano, ma non sono necessari.
- Simmetrica reale: sempre diagonalizzabile con base ortonormale.
- Controlli: somma degli autovalori = traccia, prodotto = determinante, A·P=P·D.

**Geometria analitica**
- Fai sempre il disegno.
- Prodotto scalare nullo: vettori perpendicolari. Prodotto vettoriale nullo: vettori paralleli.
- In ax+by+cz+d=0 il vettore (a,b,c) è **perpendicolare** al piano.
- Due rette nello spazio: incidenti, parallele (o coincidenti) o sghembe. Non incidenti non vuol dire parallele.
- Distanza punto-piano: |ax₀+by₀+cz₀+d|/√(a²+b²+c²).
- Gram-Schmidt: verifica i prodotti scalari alla fine.
- Coniche: determinante della matrice 3×3 per vedere se è degenere, poi determinante 2×2 dei termini di secondo grado: >0 ellisse (anche senza punti reali), <0 iperbole, =0 parabola.

**Strutture algebriche**
- Gruppo: operazione interna, associativa, neutro, inverso. Verifica tutte e quattro. Commutativo non è richiesto.
- Lagrange: l'ordine di un sottogruppo divide l'ordine del gruppo finito; il contrario non vale sempre.
- Omomorfismo iniettivo se e solo se il nucleo contiene solo il neutro.
- Polinomi: riducibile dipende dal campo. Senza radici implica irriducibile solo per grado 2 e 3.
