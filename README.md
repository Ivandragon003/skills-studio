# skills-studio

**spiegazione-chiara** è un professore personale per lo studio universitario: prima la risposta, poi il perché. È pensata per informatica, machine learning e matematica, ma vale per ogni materia.

## Modalità

| Modalità | Scrivi per esempio | Cosa succede |
|---|---|---|
| Informativa | "Cos'è il gradiente?" | Risposta immediata |
| Apprendimento | "Guidami da zero sul B-Tree" | Spiega subito la prima idea, poi un esercizio facile |
| Esercitazione | "Interrogami", "Fammi un esercizio" | Nessuna soluzione anticipata |
| Esame | "Risolvi questa prova" | Svolgimento completo |

## Download

**[Scarica spiegazione-chiara.zip](https://github.com/Ivandragon003/skills-studio/raw/main/download/spiegazione-chiara.zip)**: il pacchetto da caricare nelle IA che supportano le skill.

## Installazione

La skill segue il formato aperto Agent Skills: una cartella con `SKILL.md` e `references/`. La cartella è `plugins/spiegazione-chiara/skills/spiegazione-chiara`.

| IA | Come |
|---|---|
| **Claude** | Personalizza → Plugin → aggiungi un marketplace da repository, con l'indirizzo di questo repository |
| **Gemini** | Dalla pagina Skills estrai lo zip e carica la cartella |
| **ChatGPT**, se il tuo piano ha le Skills | Plugins → Skills → carica lo zip dal computer |
| **Codex, Gemini CLI** e simili | Copia la cartella nella loro cartella delle skill |
| **Altre IA, o piani senza skill** | Carica `altre-ia/spiegazione-chiara-completa.md` in un progetto o in chat e scrivi: "Segui le istruzioni di questo file" |

Solo l'installazione come plugin di Claude può aggiornarsi da questo repository. Nelle altre IA va ricaricata a ogni versione.

## Struttura

- `plugins/`: la skill, unica fonte da modificare
- `altre-ia/`: versione in un solo file, generata
- `tests/`: prove per verificare che la skill venga rispettata. Si parte da `tests/evaluation.md`
- `download/`: lo zip pronto da scaricare, generato
- `scripts/build.py`: rigenera il file unico e il pacchetto zip

## Aggiornare

1. Modifica la skill in `plugins/`.
2. Esegui `python scripts/build.py`.
3. Ripeti i test che riguardano la modifica.
4. Alza `version` in `plugins/spiegazione-chiara/.claude-plugin/plugin.json`.
5. Fai push su `main`.

## Contribuire

Le pull request sono benvenute: correzioni, nuove materie, nuovi test. Le indicazioni sono in [CONTRIBUTING.md](CONTRIBUTING.md).

## Licenza

[MIT](LICENSE): puoi usare, modificare e condividere la skill, mantenendo la nota di copyright.
