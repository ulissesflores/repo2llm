<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Como contribuir

[English](../../CONTRIBUTING.md) · **Português (Brasil)** · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Obrigado por dar uma olhada. Esta é uma pequena ferramenta de linha de comando (`src/contextizer.py`) que imprime a árvore de diretórios e o conteúdo de uma base de código como um único bloco de texto para um modelo de linguagem. Não tem dependências fora da biblioteca padrão do Python.

## Configuração

```bash
python3 src/contextizer.py --help
```

## Boas-vindas

Um relato de bug com o comando que você executou, o que esperava e o que aconteceu; um tipo de arquivo ou um padrão de exclusão que a ferramenta interpreta incorretamente; um erro de documentação. Uma funcionalidade nova: abra uma issue antes, para que o escopo continue pequeno.

## Regras

1. **Mantenha a ferramenta sem dependências externas.** Uma mudança que acrescente uma dependência de execução não é aceita.
2. **Versões publicadas não são editadas.** As tags `v0.1.0` a `v0.1.8` e a versão arquivada são fixas; uma correção vai em uma nova versão.
3. **Sem dados privados.** Sem caminhos pessoais, tokens ou endereços de e-mail privados.
4. **Teste o que você acrescenta.** Funcionalidade nova (uma opção de linha de comando, um padrão de exclusão, um tipo de arquivo) vem com um teste em `tests/`, adicionado no mesmo pull request; o CI roda a suíte em todo pull request.

## Pull requests

Descreva o que mudou e por quê em poucas linhas. Mantenha os commits pequenos; as mensagens de commit são em inglês, no imperativo, com título de no máximo 50 caracteres. As mudanças chegam à `main` somente por meio de um pull request que passe nas verificações do CI.

Ao contribuir, você concorda que sua contribuição seja licenciada sob Apache-2.0, conforme indicado em `LICENSE`.

## Segurança

Relate vulnerabilidades de forma privada; veja `SECURITY.md`.

A participação segue o [Código de Conduta](../../CODE_OF_CONDUCT.md).
