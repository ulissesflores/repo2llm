<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="repo2llm: Árvore de pastas mais o conteúdo dos arquivos, em um só texto de ordem fixa. 0 dependências; pasta de exemplo: 9 arquivos no disco, 5 na saída." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

**Um comando transforma um repositório em um texto que um LLM consegue ler: a árvore de pastas e, depois, o conteúdo dos arquivos que as regras mantêm, usando só a biblioteca padrão do Python.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18343437-0f766e)](https://doi.org/10.5281/zenodo.18343437)
![código: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![dependências: 0](https://img.shields.io/badge/dependencies-0-0f766e)
![testes: 30](https://img.shields.io/badge/tests-30_passing-0f766e)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18565/badge)](https://www.bestpractices.dev/projects/18565)

</div>

> [!IMPORTANT]
> **Achado.** Na pasta de exemplo [`examples/demo-project`](examples/demo-project), **5 dos 9 arquivos** chegam à saída; as regras
> padrão pulam os demais, e um arquivo de dados mantém só as primeiras linhas. O texto é, portanto, uma seleção, não uma cópia integral da pasta.
> O comportamento em um repositório real não foi medido.

> [!WARNING]
> **Não é um detector de segredos.** Um arquivo `.pem` é impresso por padrão, o próprio `.llmignore` é impresso
> e um link simbólico para um arquivo fora da pasta é seguido: liste os arquivos privados no `.llmignore` e leia a saída antes de colá-la em qualquer lugar. Se você redireciona a saída para a pasta que varre
> (`> context.txt`), a ferramenta deixa esse arquivo de fora. A versão 0.1.8 não deixa, e por um pipe (`| tee context.txt`) nenhuma versão consegue: nesse caso,
> grave a saída fora da pasta, ou ponha o nome do arquivo no `.llmignore`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="0 pacotes de terceiros; os 4 imports são da biblioteca padrão; 3.10+ versão mínima do Python; as versões 3.8 e 3.9 falham na importação; 5/9 arquivos do exemplo que chegam à saída; as regras padrão pulam os demais; 10/30 linhas de data/events.csv na saída; cinco tipos de dado e log mantêm no máximo 10" src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

**Artigo:** nenhum. O `repo2llm` é software, não o companheiro de um estudo; o registro citável é o DOI do Zenodo, em [Como citar](#como-citar).

O `repo2llm` varre uma pasta de projeto, imprime uma árvore de pastas desenhada com caracteres de desenho de linhas e depois imprime o conteúdo de cada arquivo mantido, tudo em um só texto, para a área de transferência ou para uma conversa com um modelo de linguagem.

## O que este repositório contribui

1. **Um texto, em ordem reproduzível.** A árvore vem primeiro, depois cada arquivo mantido sob um cabeçalho `FILE: <caminho relativo>`. A árvore lista as pastas antes dos arquivos e o conteúdo lista os arquivos de uma pasta antes das subpastas, cada parte ordenada por nome: a ordem se repete, mas não é a mesma nas duas partes. A saída da pasta de exemplo é idêntica byte a byte em todo Python do 3.10 ao 3.15 que roda a ferramenta.
2. **Padrões que dá para ler.** 18 nomes de pasta, 7 nomes de arquivo e 26 extensões são pulados, assim como arquivos e pastas ocultos (exceto `.llmignore` e `.llmignore.example`, que são impressos); arquivos de 5 tipos de dados e de log (`.csv`, `.log`, `.tsv`, `.jsonl`, `.sql`) mantêm no máximo as primeiras 10 linhas. Um arquivo `.llmignore` na pasta varrida acrescenta regras.
3. **Números que se reconstroem.** `python3 scripts/measure_demo.py` regera `data/demo-measurements.json`, `python3 assets/brand/make_brand.py` redesenha a arte a partir dele, e 30 testes conferem as figuras, os números principais, a saída esperada abaixo e a estrutura de cada tradução. Eles não conferem cada frase.

## Veja funcionando

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/demo-dark.gif">
  <img alt="Gravação de terminal: as primeiras 24 linhas do que python3 src/contextizer.py examples/demo-project imprime e, depois, a contagem de linhas e de bytes da saída inteira com wc" src="assets/demo/demo-light.gif" width="760">
</picture>
</p>

## Em resumo

| | |
|---|---|
| Execução | um arquivo, `src/contextizer.py`; só biblioteca padrão (4 imports: `argparse`, `os`, `pathlib`, `sys`) |
| Python | 3.10 ao 3.15 (8 interpretadores testados, 3.8 ao 3.15); 3.8 e 3.9 falham na importação |
| Entrada | qualquer pasta local |
| Saída | uma árvore de pastas e, depois, cada arquivo mantido sob um cabeçalho `FILE:`, na saída padrão |
| Regras padrão | 18 nomes de pasta, 7 nomes de arquivo, 26 extensões, arquivos e pastas ocultos (exceto `.llmignore` e o exemplo dele) |
| Truncamento | 5 tipos de arquivo mantêm no máximo 10 linhas; o aviso de corte é impresso até para um arquivo mais curto |
| Configuração | um `.llmignore` opcional na pasta varrida |
| Testes | 30 (`python3 -m pytest -q`) |

## Início rápido

```bash
git clone https://github.com/ulissesflores/repo2llm.git
cd repo2llm
python3 src/contextizer.py examples/demo-project
```

Saída esperada, as primeiras 42 de 75 linhas (o resto imprime os três arquivos incluídos que faltam):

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

Para varrer o seu projeto, passe o caminho dele e grave a saída fora dele; para a área de transferência, use um pipe (`| pbcopy` no macOS):

```bash
python3 src/contextizer.py /caminho/do/projeto > /tmp/context.txt
```

### `.llmignore`

Crie um arquivo `.llmignore` na raiz do projeto que você varre. A sintaxe é mínima de propósito, e o `.llmignore.example` serve de modelo:

- `nome/` ignora uma pasta pelo nome, em qualquer profundidade;
- `*.ext` ignora uma extensão, escrita em minúsculas com um ponto (`*.KEY` e `*.tar.zz` não correspondem a nenhum arquivo);
- `arquivo` ignora um nome de arquivo exato, em qualquer profundidade; não há curinga em nome (`secret-*.txt` corresponde apenas a um arquivo que se chame literalmente assim), e um caminho como `conf/creds.json` não corresponde a nada.

```txt
# pastas, pelo nome
dist/
# extensões
*.pem
*.key
# nomes de arquivo exatos
context.txt
```

## Resultados

Cada arquivo da pasta de exemplo, medido em 2026-12-22 (`tests/test_brand_numbers.py` confere cada linha com a pasta):

| Arquivo | Bytes | Na saída |
|---|---:|---|
| `.editorconfig` | 12 | ✗ pulado: arquivo oculto |
| `README.md` | 87 | ✓ incluído |
| `coverage/summary.txt` | 1.891 | ✗ pulado: nome de pasta ignorado |
| `data/events.csv` | 468 | ✓ incluído, truncado em 10 linhas |
| `docs/diagram.svg` | 184 | ✗ pulado: extensão ignorada |
| `docs/notes.md` | 87 | ✓ incluído |
| `node_modules/left-pad/index.js` | 2.477 | ✗ pulado: nome de pasta ignorado |
| `src/greet.js` | 179 | ✓ incluído |
| `src/index.js` | 166 | ✓ incluído |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="Pasta de exemplo: bytes no disco contra bytes na saída: Todos os arquivos da pasta de exemplo 5.551; Arquivos que chegam à saída, antes do corte 987; A saída em si, com árvore e separadores 1.915" src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

A saída (1.915 bytes) é menor que a pasta (5.551 bytes) porque deixa de fora os quatro arquivos pulados e as linhas cortadas do arquivo de dados, e maior que os arquivos que ela imprime antes do corte (987 bytes) porque acrescenta a árvore e um cabeçalho para cada arquivo. Como isso escala para um repositório real não foi medido aqui.

## O que é e o que não é afirmado

| Afirmado (e testado) | Não afirmado |
|---|---|
| A ferramenta imprime uma árvore e, depois, cada arquivo mantido, em ordem reproduzível; na pasta de exemplo a saída é idêntica byte a byte no Python 3.10 ao 3.15 | Saída idêntica em outros sistemas operacionais ou sistemas de arquivos (só o macOS foi medido), ou a mesma ordem na árvore e no conteúdo |
| A ferramenta importa 0 pacotes fora da biblioteca padrão | Que não tenha defeitos: os 30 testes conferem os exemplos que contêm |
| Roda no Python 3.10 ao 3.15 e falha na importação nas versões 3.8 e 3.9 (datado de 2026-12-23, `data/frozen-measurements.json`) | Suporte a Python anterior ao 3.10 |
| Arquivos e pastas ocultos (exceto `.llmignore` e o exemplo dele), nomes e extensões da lista são pulados, assim como o que uma regra do `.llmignore` indica; o arquivo de dados mantém 10 linhas; um link para pasta aparece só pelo nome (a versão 0.1.8 entra nele ao montar a árvore, e links em ciclo podem travá-la) | Detecção de segredos, contagem de tokens, leitura de `.gitignore`, curingas em nomes do `.llmignore`, regras de extensão com maiúsculas ou mais de um ponto, restrição dos links simbólicos à pasta (um link para arquivo fora da pasta é impresso), limite de tamanho para arquivos fora dos tipos cortados, ou um aviso de corte correto para arquivo curto: um arquivo `.pem` é impresso se você não o listar |
| Com a saída redirecionada para dentro da pasta varrida, o arquivo fica fora da árvore e do conteúdo, em todos os interpretadores testados ([ADR 0002](docs/adr/0002-output-safety-self-inclusion.md)) | O mesmo por um pipe (`\| tee`), em que o arquivo é impresso, ou na versão 0.1.8, que o imprime; as duas soluções do `.llmignore` e da saída fora da pasta foram executadas e funcionam |
| Tamanhos da pasta de exemplo e da sua saída | Velocidade, memória ou tamanho da saída num repositório real, ou qualquer comparação com outras ferramentas |

## Integridade

Este repositório não tem cadeia de hash nem manifesto assinado, e não afirma ter. O que você mesmo pode conferir:

```bash
python3 scripts/measure_demo.py      # regrava data/demo-measurements.json
python3 assets/brand/make_brand.py   # redesenha assets/brand/*.svg e facts.json
git status --short assets data       # não imprime nada quando a arte e os dados versionados estão em dia
python3 -m pytest -q                 # 30 testes (pip install pytest)
```

- As versões do Python e o teste de redirecionamento são um registro datado, `data/frozen-measurements.json` (macOS, arm64, 2026-12-23). `python3 scripts/freeze_measurements.py` imprime um registro no mesmo formato para a sua máquina (precisa do `uv` e dos interpretadores; `--write` substitui o arquivo versionado).
- O registro de software arquivado é o DOI do Zenodo, em [Como citar](#como-citar).

## Estrutura

```text
src/contextizer.py               a ferramenta: um arquivo, só biblioteca padrão
examples/demo-project/           a pasta por trás dos números de arquivos, de corte e de tamanho da saída
scripts/measure_demo.py          mede a ferramenta na pasta de exemplo -> data/demo-measurements.json
scripts/freeze_measurements.py   registro datado das versões do Python e do teste de redirecionamento
data/                            arquivos de medição e a lista de registros do Zenodo
assets/brand/                    arte do README desenhada por código (make_brand.py) e a marca do laboratório
assets/demo/                     gravações de terminal da execução de exemplo
tests/                           comportamento da ferramenta e números do README
docs/adr/                        decisões de arquitetura
docs/community/                  textos de contribuição e de conduta em mais quatro idiomas
.github/                         CI, CodeQL, Scorecard, Dependabot e modelos de issue e de pull request
```

## Contribuir, segurança, licença

[Como contribuir](docs/community/CONTRIBUTING.pt-BR.md) · [Código de Conduta](docs/community/CODE_OF_CONDUCT.pt-BR.md) · [SECURITY.md](SECURITY.md) (em inglês; relate vulnerabilidades em privado) · código e arte do README sob [Apache-2.0](LICENSE); veja o [`NOTICE`](NOTICE) para a marca do laboratório, que é reservada.

## Autoria

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

[Página do projeto](https://ulissesflores.com/repositorios/repo2llm)

## Como citar

```bibtex
@software{flores_2026_repo2llm,
  author       = {Flores, Carlos Ulisses},
  title        = {repo2llm},
  year         = {2026},
  version      = {0.1.8},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.18343437},
  url          = {https://doi.org/10.5281/zenodo.18343437}
}
```

O DOI acima é o DOI de conceito do repo2llm: sempre resolve para o registro mais recente do Zenodo. Os registros do Zenodo estão ambos rotulados `v0.1.1` e intitulados "LLM Contextizer", o nome anterior deste projeto (`10.5281/zenodo.18343438` e o mais novo `10.5281/zenodo.18343563`, [lista de registros](data/zenodo-records-2026-12-22.json), lida em 2026-12-22); nenhum registro traz a versão do repositório, 0.1.8, que é a nomeada por [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

## Referências

- Decisões de arquitetura: [0001, zero dependências](docs/adr/0001-zero-dependencies.md); [0002, segurança da saída](docs/adr/0002-output-safety-self-inclusion.md); [0003, arquivos da comunidade](docs/adr/0003-community-health-files-and-a-private-conduct-channel.md); [0004, arte do README e cinco idiomas](docs/adr/0004-readme-art-and-five-languages.md).
- Documentação do Python: [`os.walk`](https://docs.python.org/3/library/os.html#os.walk) e [`pathlib`](https://docs.python.org/3/library/pathlib.html), a função e o módulo de caminhos que a ferramenta usa para percorrer uma pasta.
