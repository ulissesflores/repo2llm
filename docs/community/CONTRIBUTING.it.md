<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Come contribuire

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Grazie per l'attenzione. Questo è un piccolo strumento da riga di comando (`src/contextizer.py`) che stampa l'albero di una directory e il contenuto di una
codebase come un unico blocco di testo per un modello linguistico. Non ha dipendenze al di fuori della libreria standard di Python.

## Configurazione

```bash
python3 src/contextizer.py --help
```

## Benvenuto

Una segnalazione di bug con il comando che hai eseguito, ciò che ti aspettavi e ciò che è successo; un tipo di file o un pattern di esclusione che lo strumento gestisce
male; un errore nella documentazione. Una nuova funzionalità: apri prima una issue, così l'ambito resta ridotto.

## Regole

1. **Mantienilo senza dipendenze.** Una modifica che aggiunge una dipendenza di runtime non viene accettata.
2. **Le versioni pubblicate non si modificano.** I tag da `v0.1.0` a `v0.1.8` e la versione archiviata sono fissi; una correzione va in una nuova versione.
3. **Nessun dato privato.** Niente percorsi personali, token o indirizzi e-mail privati.
4. **Testa ciò che aggiungi.** Una funzionalità nuova (un'opzione da riga di comando, un pattern di esclusione, un tipo di file) arriva con un test in `tests/`, aggiunto nella stessa pull request; la CI esegue la suite a ogni pull request.

## Pull request

Descrivi che cosa è cambiato e perché in poche righe. Tieni i commit piccoli; i messaggi di commit sono in inglese, all'imperativo, con un titolo di
al massimo 50 caratteri. Le modifiche arrivano su `main` solo tramite una pull request che supera i controlli della CI.

Contribuendo accetti che il tuo contributo sia concesso in licenza Apache-2.0, come indicato in `LICENSE`.

## Sicurezza

Segnala le vulnerabilità in privato; vedi `SECURITY.md`.

La partecipazione è regolata dal [Codice di Condotta](../../CODE_OF_CONDUCT.md).
