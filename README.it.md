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
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18565/badge)](https://www.bestpractices.dev/projects/18565)

</div>

> [!IMPORTANT]
> **Risultato.** Nella cartella di esempio [`examples/demo-project`](examples/demo-project), **9 file** su disco (5.551 byte)
> diventano **5 file** in un output di 75 righe e 1.915 byte; gli altri 4 sono saltati dalle regole predefinite, e il file
> di dati conserva **10 delle sue 30 righe**. Lo strumento importa **0** pacchetti di terze parti e funziona su **Python da 3.10 a 3.15**,
> con output identico byte per byte su tutti; Python 3.8 e 3.9 falliscono all'importazione. Misurato il 2026-12-22 da
> `scripts/measure_demo.py` e `scripts/freeze_measurements.py`.

> [!WARNING]
> **Non è un rilevatore di segreti, e il reindirizzamento dentro la cartella scansionata non viene escluso.** Un file `.pem` viene stampato per impostazione predefinita, viene stampato anche lo stesso `.llmignore`
> e un collegamento simbolico a un file fuori dalla cartella viene seguito: elenchi i file privati in `.llmignore` e legga l'output prima di incollarlo altrove. Se scrive l'output nella cartella che scansiona
> (`... > context.txt`), il file compare nel proprio albero e nel proprio blocco, e può contenere anche una copia di ciò che vi era già stato scritto: nel test di
> `scripts/freeze_measurements.py` l'ha contenuta su Python da 3.10 a 3.13 e, su 3.14 e 3.15, solo con `python3 -u` (macOS, 2026-12-22); il risultato dipende dal buffer di output e dalla dimensione dei file.
> Scriva l'output fuori dalla cartella, oppure metta il nome del file in `.llmignore`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="0 pacchetti di terze parti importati dallo strumento; i suoi 4 import sono tutti della libreria standard; 3.10+ Python più vecchio che esegue lo strumento; Python 3.8 e 3.9 falliscono all'importazione; 5/9 file della cartella di esempio che arrivano nell'output; nascosti, node_modules/, coverage/ e .svg sono saltati; 10/30 righe di data/events.csv nell'output; .csv, .log, .tsv, .jsonl e .sql conservano al massimo 10 righe" src="assets/brand/cards-it-light.svg" width="100%">
</picture>

**Articolo:** nessuno. `repo2llm` è software, non il materiale di accompagnamento di uno studio; il riferimento citabile è il DOI di Zenodo, in [Come citare](#come-citare).

`repo2llm` scansiona la cartella di un progetto, stampa un albero delle cartelle disegnato con caratteri per il disegno di linee e poi stampa il contenuto di ogni file, tutto in un unico testo, per gli appunti o per una conversazione con un modello linguistico.

## Che cosa contribuisce questo repository

1. **Un testo, in ordine riproducibile.** Prima l'albero, poi ogni file sotto un'intestazione `FILE: <percorso relativo>`. L'albero elenca le cartelle prima dei file e il contenuto elenca i file di una cartella prima delle sue sottocartelle, ciascuna parte ordinata per nome: l'ordine si ripete, ma non è lo stesso nelle due parti. L'output della cartella di esempio è identico byte per byte su ogni Python da 3.10 a 3.15 che esegue lo strumento.
2. **Valori predefiniti leggibili.** Sono saltati 18 nomi di cartella, 7 nomi di file e 26 estensioni, e anche i file nascosti (tranne `.llmignore` e `.llmignore.example`, che vengono stampati); i file di 5 tipi di dati e di log (`.csv`, `.log`, `.tsv`, `.jsonl`, `.sql`) conservano al massimo le prime 10 righe. Un file `.llmignore` nella cartella scansionata aggiunge regole.
3. **Numeri che si ricostruiscono.** `python3 scripts/measure_demo.py` rigenera `data/demo-measurements.json`, `python3 assets/brand/make_brand.py` ridisegna la grafica a partire da esso, e 25 test falliscono quando una figura, un numero, l'output atteso qui sotto o la struttura di una traduzione si discosta.

## Lo strumento in azione

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/demo-dark.gif">
  <img alt="Registrazione del terminale: le prime 24 righe di ciò che python3 src/contextizer.py examples/demo-project stampa e, poi, il conteggio di righe e di byte dell'intero output con wc" src="assets/demo/demo-light.gif" width="760">
</picture>
</p>

## In sintesi

| | |
|---|---|
| Esecuzione | un file, `src/contextizer.py`; solo libreria standard (4 import: `argparse`, `os`, `pathlib`, `sys`) |
| Python | da 3.10 a 3.15 (8 interpreti provati, da 3.8 a 3.15); 3.8 e 3.9 falliscono all'importazione |
| Input | qualsiasi cartella locale |
| Output | un albero delle cartelle e poi ogni file sotto un'intestazione `FILE:`, sullo standard output |
| Regole predefinite | 18 nomi di cartella, 7 nomi di file, 26 estensioni, file nascosti (tranne `.llmignore` e il suo esempio) |
| Troncamento | 5 tipi di file conservano al massimo 10 righe; l'avviso di taglio viene stampato anche per un file più corto |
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

- `nome/` ignora una cartella per nome, a qualsiasi profondità;
- `*.ext` ignora un'estensione, scritta in minuscolo con un punto (`*.KEY` e `*.tar.zz` non corrispondono a nulla);
- `file` ignora un nome di file esatto, a qualsiasi profondità; non c'è jolly in un nome (`secret-*.txt` corrisponde solo a un file che si chiami letteralmente così).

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
| `.editorconfig` | 12 | ✗ saltato: file nascosto |
| `README.md` | 87 | ✓ incluso |
| `coverage/summary.txt` | 1.891 | ✗ saltato: nome di cartella ignorato |
| `data/events.csv` | 468 | ✓ incluso, troncato a 10 righe |
| `docs/diagram.svg` | 184 | ✗ saltato: estensione ignorata |
| `docs/notes.md` | 87 | ✓ incluso |
| `node_modules/left-pad/index.js` | 2.477 | ✗ saltato: nome di cartella ignorato |
| `src/greet.js` | 179 | ✓ incluso |
| `src/index.js` | 166 | ✓ incluso |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Cartella di esempio: byte su disco contro byte nell'output: Tutti i file della cartella di esempio 5.551; File che arrivano nell'output, prima del taglio 987; L'output stesso, con albero e separatori 1.915" src="assets/brand/chart-it-light.svg" width="100%">
</picture>

L'output (1.915 byte) è più piccolo della cartella (5.551 byte) perché lascia fuori i quattro file saltati e le righe tagliate del file di dati, e più grande dei file che stampa prima del taglio (987 byte) perché aggiunge l'albero e un'intestazione per ogni file. Come questo scali su un repository reale non è stato misurato qui.

## Che cosa si afferma e che cosa no

| Affermato (e testato) | Non affermato |
|---|---|
| Lo strumento stampa un albero e poi ogni file, in ordine riproducibile; sulla cartella di esempio l'output è identico byte per byte su Python da 3.10 a 3.15 | Output identico su altri sistemi operativi o file system (è stato misurato solo macOS), o lo stesso ordine nell'albero e nel contenuto |
| Lo strumento importa 0 pacchetti al di fuori della libreria standard | Che sia privo di difetti: i 25 test verificano gli esempi che contengono, e il test di reindirizzamento esistente non rileva il comportamento descritto più sotto |
| Funziona su Python da 3.10 a 3.15 e fallisce all'importazione sulle versioni 3.8 e 3.9 (datato 2026-12-22, `data/frozen-measurements.json`) | Supporto a Python precedente a 3.10 |
| File nascosti (tranne `.llmignore` e il suo esempio), nomi di cartella ed estensioni dell'elenco sono saltati; il file di dati conserva 10 righe | Rilevamento di segreti, conteggio dei token, lettura di `.gitignore`, jolly nei nomi di `.llmignore`, regole di estensione con maiuscole o più di un punto, restrizione dei collegamenti simbolici alla cartella (un collegamento a un file fuori dalla cartella viene stampato), un limite di dimensione per i file fuori dai tipi tagliati, o un avviso di taglio corretto per un file corto: un file `.pem` viene stampato se non lo si elenca |
| Con l'output reindirizzato dentro la cartella scansionata, il file compare nel proprio albero e nel proprio blocco; le due soluzioni con `.llmignore` e con l'output fuori dalla cartella sono state provate e funzionano | L'esclusione che descrive l'[ADR 0002](docs/adr/0002-output-safety-self-inclusion.md): su macOS non avviene, su nessuno degli interpreti testati; se il file contenga anche una copia del proprio output dipende dal buffer e dalla dimensione dei file |
| Dimensioni della cartella di esempio e del suo output | Velocità, memoria o dimensione dell'output su un repository reale, né alcun confronto con altri strumenti |

## Integrità

Questo repository non ha una catena di hash né un manifesto firmato, e non afferma di averli. Che cosa può verificare da sé:

```bash
python3 scripts/measure_demo.py      # riscrive data/demo-measurements.json
python3 assets/brand/make_brand.py   # ridisegna assets/brand/*.svg e facts.json
git status --short assets data       # non stampa nulla quando grafica e dati versionati sono aggiornati
python3 -m pytest -q                 # 25 test (pip install pytest)
```

- Le versioni di Python e il test di reindirizzamento sono un registro datato, `data/frozen-measurements.json` (macOS, arm64, 2026-12-22). `python3 scripts/freeze_measurements.py` stampa un registro con lo stesso formato per la sua macchina (servono `uv` e gli interpreti; `--write` sostituisce il file versionato).
- Il registro del software archiviato è il DOI di Zenodo, in [Come citare](#come-citare).

## Struttura

```text
src/contextizer.py               lo strumento: un file, solo libreria standard
examples/demo-project/           la cartella dietro i numeri di file, di taglio e di dimensione dell'output
scripts/measure_demo.py          misura lo strumento sulla cartella di esempio -> data/demo-measurements.json
scripts/freeze_measurements.py   registro datato delle versioni di Python e del test di reindirizzamento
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
- Documentazione di Python: [`os.walk`](https://docs.python.org/3/library/os.html#os.walk) e [`pathlib`](https://docs.python.org/3/library/pathlib.html), la funzione e il modulo dei percorsi che lo strumento usa per percorrere una cartella.
