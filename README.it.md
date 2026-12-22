<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="repo2llm: Albero delle cartelle più il contenuto dei file, in un unico testo di ordine fisso. 0 dipendenze; cartella di esempio: 9 file su disco, 5 nell'output." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

**Un comando trasforma un repository in un testo che un LLM può leggere: l'albero delle cartelle e poi il contenuto di ogni file, usando solo la libreria standard di Python.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18343438-0f766e)](https://doi.org/10.5281/zenodo.18343438)
![codice: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![dipendenze: 0](https://img.shields.io/badge/dependencies-0-0f766e)
![test: 25](https://img.shields.io/badge/tests-25_passing-0f766e)

</div>

> [!IMPORTANT]
> **Risultato.** Nella cartella di esempio [`examples/demo-project`](examples/demo-project), **9 file** su disco (5.551 byte)
> diventano **5 file** in un output di 75 righe e 1.915 byte; gli altri 4 sono saltati dalle regole predefinite, e il file
> di dati conserva **10 delle sue 30 righe**. Lo strumento importa **0** pacchetti di terze parti e funziona su **Python da 3.10 a 3.15**,
> con output identico byte per byte su tutti; Python 3.8 e 3.9 si fermano all'importazione. Misurato il 2026-12-22 da
> `scripts/measure_demo.py` e `scripts/freeze_measurements.py`.

> [!WARNING]
> **Non è un rilevatore di segreti, e il reindirizzamento dentro la cartella scansionata non viene escluso.** Un file `.pem` viene stampato per impostazione predefinita:
> elenchi i file privati in `.llmignore` e legga l'output prima di incollarlo altrove. Se scrive l'output nella cartella che scansiona
> (`... > context.txt`), il file compare nel proprio albero e nel proprio blocco; su Python da 3.10 a 3.13 contiene anche una copia di ciò che era già stato scritto
> (su 3.14 e 3.15 solo con `python3 -u`; macOS, 2026-12-22). Scriva l'output fuori dalla cartella, oppure metta il nome del file in `.llmignore`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="0 pacchetti di terze parti importati dallo strumento; i suoi 4 import sono tutti della libreria standard; 3.10+ Python più vecchio che esegue lo strumento; Python 3.8 e 3.9 si ferma all'importazione; 5/9 file della cartella di esempio che arrivano nell'output; nascosti, node_modules/, coverage/ e .svg sono saltati; 10/30 righe di data/events.csv che arrivano nell'output; ogni file .csv, .log, .tsv, .jsonl e .sql è tagliato a 10 righe" src="assets/brand/cards-it-light.svg" width="100%">
</picture>

**Articolo:** nessuno. `repo2llm` è software, non il materiale di accompagnamento di uno studio; il riferimento citabile è il DOI di Zenodo, in [Come citare](#come-citare).

`repo2llm` scansiona la cartella di un progetto, stampa un albero ASCII e poi stampa il contenuto di ogni file, tutto in un unico testo, per gli appunti o per una conversazione con un modello linguistico.

## Che cosa contribuisce questo repository

1. **Un testo, in ordine fisso.** Prima l'albero, poi ogni file sotto un'intestazione `FILE: <percorso relativo>`, in ordine fisso e ordinato. L'output della cartella di esempio è identico byte per byte su ogni Python da 3.10 a 3.15 che esegue lo strumento.
2. **Valori predefiniti leggibili.** Sono saltati 18 nomi di cartella, 7 nomi di file e 26 estensioni, e anche i file nascosti; i file di 5 tipi di dati e di log (`.csv`, `.log`, `.tsv`, `.jsonl`, `.sql`) conservano solo le prime 10 righe. Un file `.llmignore` nella cartella scansionata aggiunge regole.
3. **Numeri che si ricostruiscono.** `python3 scripts/measure_demo.py` rigenera `data/demo-measurements.json`, `python3 assets/brand/make_brand.py` ridisegna la grafica a partire da esso, e 25 test falliscono quando una figura, un README o un numero si discosta.

## Guardalo in azione

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/demo-dark.gif">
  <img alt="Registrazione del terminale: python3 src/contextizer.py examples/demo-project stampa l'albero delle cartelle e il contenuto dei file inclusi; una seconda esecuzione con wc mostra la dimensione dell'output" src="assets/demo/demo-light.gif" width="760">
</picture>
</p>

## In sintesi

| | |
|---|---|
| Esecuzione | un file, `src/contextizer.py`; solo libreria standard (4 import: `argparse`, `os`, `pathlib`, `sys`) |
| Python | da 3.10 a 3.15 (8 interpreti provati, da 3.8 a 3.15); 3.8 e 3.9 falliscono all'importazione |
| Input | qualsiasi cartella locale |
| Output | un albero ASCII e poi ogni file sotto un'intestazione `FILE:`, sullo standard output |
| Regole predefinite | 18 nomi di cartella, 7 nomi di file, 26 estensioni, file nascosti |
| Taglio | 5 tipi di file tagliati a 10 righe |
| Configurazione | un `.llmignore` facoltativo nella cartella scansionata |
| Test | 25 (`python3 -m pytest -q`) |

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/repo2llm.git
cd repo2llm
python3 src/contextizer.py examples/demo-project
```

Output atteso, le prime 42 di 75 righe (il resto stampa i tre file inclusi rimanenti):

```text
PROJECT STRUCTURE:
==================
Root: demo-project
├── data
│   └── events.csv
├── docs
│   └── notes.md
├── src
│   ├── greet.js
│   └── index.js
└── README.md


PROJECT FILE CONTENTS:

================================================================================
FILE: README.md
================================================================================

# demo-project

A tiny project that shows what repo2llm prints and what it leaves out.


================================================================================
FILE: data/events.csv
================================================================================

[NOTE: File truncated to first 10 lines]

id,event,value
1,page_view,37
2,page_view,74
3,page_view,10
4,page_view,47
5,page_view,84
6,page_view,20
7,page_view,57
8,page_view,94
9,page_view,30

... [REMAINING CONTENT HIDDEN] ...
```

Per scansionare il suo progetto, passi il suo percorso e scriva l'output fuori da esso; per gli appunti, usi una pipe (`| pbcopy` su macOS):

```bash
python3 src/contextizer.py /percorso/del/progetto > /tmp/context.txt
```

### `.llmignore`

Crei un file `.llmignore` nella radice del progetto che scansiona. La sintassi è minima di proposito, e `.llmignore.example` serve da modello:

- `nome/` ignora una cartella per nome;
- `*.ext` ignora un'estensione;
- `file` ignora un nome di file esatto (non c'è jolly in un nome: `secret-*.txt` non corrisponde a nulla).

```txt
# cartelle, per nome
dist/
# estensioni
*.pem
*.key
# nomi di file esatti
context.txt
```

## Risultati

Ogni file della cartella di esempio, misurato il 2026-12-22 (`tests/test_brand_numbers.py` verifica ogni riga con la cartella):

| File | Byte | Nell'output |
|---|---:|---|
| `.editorconfig` | 12 | saltato: file nascosto |
| `README.md` | 87 | incluso |
| `coverage/summary.txt` | 1.891 | saltato: nome di cartella ignorato |
| `data/events.csv` | 468 | incluso, tagliato a 10 righe |
| `docs/diagram.svg` | 184 | saltato: estensione ignorata |
| `docs/notes.md` | 87 | incluso |
| `node_modules/left-pad/index.js` | 2.477 | saltato: nome di cartella ignorato |
| `src/greet.js` | 179 | incluso |
| `src/index.js` | 166 | incluso |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Cartella di esempio: byte su disco contro byte nell'output: Tutti i file della cartella di esempio 5.551; File che arrivano nell'output, prima del taglio 987; L'output stesso, con albero e separatori 1.915" src="assets/brand/chart-it-light.svg" width="100%">
</picture>

L'output (1.915 byte) è più grande dei file che stampa prima del taglio (987 byte) perché aggiunge l'albero e un'intestazione per ogni file; in una cartella così piccola la cornice pesa più di quanto risparmino i file saltati. Come questo scali su un repository reale non è stato misurato qui.

## Che cosa si afferma e che cosa no

| Affermato (e testato) | Non affermato |
|---|---|
| Lo strumento stampa un albero e poi ogni file, in ordine fisso e ordinato; sulla cartella di esempio l'output è identico byte per byte su Python da 3.10 a 3.15 | Output identico su altri sistemi operativi o file system: è stato misurato solo macOS |
| Lo strumento importa 0 pacchetti al di fuori della libreria standard | Che sia privo di difetti; i 25 test fissano il comportamento descritto qui |
| Funziona su Python da 3.10 a 3.15 e fallisce all'importazione su 3.8 e 3.9 (datato 2026-12-22, `data/frozen-measurements.json`) | Supporto a Python precedente a 3.10 |
| File nascosti, nomi di cartella ed estensioni dell'elenco sono saltati; il file di dati conserva 10 righe | Rilevamento di segreti, conteggio dei token, lettura di `.gitignore` o jolly nei nomi di `.llmignore`: un file `.pem` viene stampato se non lo si elenca |
| Con l'output reindirizzato dentro la cartella scansionata, il file compare nel proprio albero e nel proprio blocco; i rimedi con `.llmignore` e con l'output fuori dalla cartella sono stati eseguiti e funzionano | L'esclusione che descrive l'[ADR 0002](docs/adr/0002-output-safety-self-inclusion.md): su macOS non avviene, su nessuno degli interpreti misurati |
| Dimensioni della cartella di esempio e del suo output | Velocità, memoria o dimensione dell'output su un repository reale, né alcun confronto con altri strumenti |

## Integrità

Questo repository non ha una catena di hash né un manifesto firmato, e non afferma di averli. Che cosa può verificare da sé:

```bash
python3 scripts/measure_demo.py      # riscrive data/demo-measurements.json
python3 assets/brand/make_brand.py   # ridisegna assets/brand/*.svg e facts.json
git status --short                   # non stampa nulla quando i file versionati sono aggiornati
python3 -m pytest -q                 # 25 test (pip install pytest)
```

- Le versioni di Python e la sonda del reindirizzamento sono un registro datato, `data/frozen-measurements.json` (macOS, arm64, 2026-12-22). `python3 scripts/freeze_measurements.py` le misura di nuovo sulla sua macchina (servono `uv` e gli interpreti).
- Il registro del software archiviato è il DOI di Zenodo, in [Come citare](#come-citare).

## Struttura

```text
src/contextizer.py               lo strumento: un file, solo libreria standard
examples/demo-project/           la cartella su cui è misurato ogni numero di questo README
scripts/measure_demo.py          misura lo strumento sulla cartella di esempio -> data/demo-measurements.json
scripts/freeze_measurements.py   registro datato delle versioni di Python e della sonda di reindirizzamento
data/                            file di misura e l'elenco dei record di Zenodo
assets/brand/                    grafica del README disegnata da codice (make_brand.py) e marchio del laboratorio
assets/demo/                     registrazioni del terminale dell'esecuzione di esempio
tests/                           comportamento dello strumento e numeri del README
docs/adr/                        decisioni di architettura
docs/community/                  testi su contributi e condotta in altre quattro lingue
.github/                         CI, CodeQL, Scorecard, Dependabot e modelli di issue e di pull request
```

## Contribuire, sicurezza, licenza

[Come contribuire](docs/community/CONTRIBUTING.it.md) · [Codice di condotta](docs/community/CODE_OF_CONDUCT.it.md) · [SECURITY.md](SECURITY.md) (in inglese; segnali le vulnerabilità in privato) · codice e grafica del README sotto [Apache-2.0](LICENSE); veda il [`NOTICE`](NOTICE) per il marchio del laboratorio, che è riservato.

## Crediti

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Come citare

```bibtex
@software{flores_2026_repo2llm,
  author       = {Flores, Carlos Ulisses},
  title        = {repo2llm},
  year         = {2026},
  version      = {v0.1.1},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.18343438},
  url          = {https://doi.org/10.5281/zenodo.18343438}
}
```

Il DOI qui sopra è il record di Zenodo della versione `v0.1.1`, che ha il titolo "LLM Contextizer", il nome precedente di questo progetto. Il 2026-12-22 il DOI di concetto `10.5281/zenodo.18343437` elencava due record etichettati `v0.1.1`: `10.5281/zenodo.18343438`, citato qui e in `CITATION.cff`, e il più recente, `10.5281/zenodo.18343563` ([elenco dei record](data/zenodo-records-2026-12-22.json)). I file [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json) indicano la versione del repository, 0.1.8.

## Riferimenti

- Decisioni di architettura: [0001, zero dipendenze](docs/adr/0001-zero-dependencies.md); [0002, sicurezza dell'output](docs/adr/0002-output-safety-self-inclusion.md); [0003, file della comunità](docs/adr/0003-community-health-files-and-a-private-conduct-channel.md); [0004, grafica del README e cinque lingue](docs/adr/0004-readme-art-and-five-languages.md).
- Documentazione di Python: [`os.walk`](https://docs.python.org/3/library/os.html#os.walk) e [`pathlib`](https://docs.python.org/3/library/pathlib.html), le due chiamate che lo strumento usa per percorrere una cartella.
