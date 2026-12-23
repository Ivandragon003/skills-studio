# skills-studio

**spiegazione-chiara** è un professore personale per lo studio universitario: prima la risposta, poi il perché. È pensata per informatica, machine learning e matematica, ma vale per ogni materia.

## Modalità

| Modalità | Scrivi per esempio | Cosa succede |
|---|---|---|
| Informativa | "Cos'è il gradiente?" | Risposta immediata |
| Apprendimento | "Guidami da zero sul B-Tree" | Spiega subito la prima idea, poi un esercizio facile |
| Esercitazione | "Interrogami", "Fammi un esercizio" | Nessuna soluzione anticipata |
| Esame | "Risolvi questa prova" | Svolgimento completo |
| Appunti | "Devo studiare questi appunti" | Capitolo per capitolo, partendo dall'essenziale |
| Ripasso | "Per oggi basta", poi "Riprendiamo" con la scheda allegata | Scheda degli errori da salvare; la volta dopo si riparte da lì |

## Installazione

La skill è un solo file, `SKILL.md`, nel formato aperto Agent Skills: lo stesso file vale per tutte le IA.

**Da scaricare:** [spiegazione-chiara.zip](https://github.com/Ivandragon003/skills-studio/raw/main/download/spiegazione-chiara.zip) · [SKILL.md](https://github.com/Ivandragon003/skills-studio/blob/main/plugins/spiegazione-chiara/skills/spiegazione-chiara/SKILL.md)

| IA | Come |
|---|---|
| **Claude** | Personalizza → Plugin → aggiungi un marketplace da repository, con l'indirizzo di questo repository. In alternativa carica lo zip tra le skill |
| **Claude Code** | I due comandi qui sotto |
| **Codex** | I due comandi qui sotto |
| **Gemini** (sito) | Skills → Create → Upload → scegli `SKILL.md`, non lo zip |
| **Gemini CLI** | Il comando qui sotto |
| **ChatGPT**, se il tuo piano ha le Skills | Plugins → Skills → Add → Upload from your computer → lo zip |
| **ChatGPT senza Skills e altre IA** | Carica `altre-ia/spiegazione-chiara-completa.md` in un progetto o in chat e scrivi: "Segui le istruzioni di questo file" |

Claude Code:
```
claude plugin marketplace add Ivandragon003/skills-studio
claude plugin install spiegazione-chiara@skills-studio
```

Codex:
```
codex plugin marketplace add Ivandragon003/skills-studio
codex plugin add spiegazione-chiara@skills-studio
```

Gemini CLI:
```
gemini skills install https://github.com/Ivandragon003/skills-studio.git --path plugins/spiegazione-chiara/skills/spiegazione-chiara
```

Dove carichi un file a mano, va ricaricato a ogni versione.

## Il metodo del tuo professore

La skill segue la prassi generale di ogni materia. Se il tuo corso vuole nomi, notazione o passaggi diversi, scrivili in un file di 10-20 righe e mettilo nel progetto o allegalo alla chat: la skill lo legge prima di rispondere. Tienilo privato se contiene materiale del corso.

## Struttura

- `plugins/`: la skill, unica fonte da modificare
- `altre-ia/`: le sole istruzioni, per le IA senza skill, generate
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

Le pull request sono benvenute: correzioni, regole valide per più materie, nuovi test. Le indicazioni sono in [CONTRIBUTING.md](CONTRIBUTING.md).

## Licenza

[MIT](LICENSE): puoi usare, modificare e condividere la skill, mantenendo la nota di copyright.
