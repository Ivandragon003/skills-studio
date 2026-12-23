# Contribuire

Grazie! Le pull request sono benvenute, anche piccole.

## Cosa serve di più

- Errori trovati usando la skill su esercizi veri.
- Regole per una materia solo se il modello da solo sbaglia: un file in `references/`, richiamato da `SKILL.md`. La skill deve restare corta.
- Nuovi test in `tests/`.
- Prove su altre IA, con i risultati.

## Come fare

1. Fai un fork e crea un ramo.
2. Modifica solo la skill in `plugins/`. I file in `altre-ia/` e `download/` sono generati.
3. Se aggiungi un file di materia, inseriscilo anche in `REFS` dentro `scripts/build.py`.
4. Esegui `python scripts/build.py`.
5. Prova i test che riguardano la modifica, come spiegato in `tests/evaluation.md`.
6. Apri la pull request: scrivi cosa cambia, perché, e un esempio prima e dopo.

## Regole

- Ogni regola nuova nasce da un errore reale o da una fonte affidabile, da indicare.
- Non caricare tracce d'esame, slide o appunti di altri: scrivi un esercizio equivalente.
- Italiano semplice e frasi brevi.

Contribuendo accetti che il tuo contributo sia distribuito con licenza MIT.
