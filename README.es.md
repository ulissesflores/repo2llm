<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="repo2llm: Árbol de carpetas más el contenido de los archivos, en un solo texto de orden fijo. 0 dependencias; carpeta de ejemplo: 9 archivos en disco, 5 en la salida." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

**Un comando convierte un repositorio en un texto que un LLM puede leer: el árbol de carpetas y, a continuación, el contenido de cada archivo, usando solo la biblioteca estándar de Python.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18343438-0f766e)](https://doi.org/10.5281/zenodo.18343438)
![código: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![dependencias: 0](https://img.shields.io/badge/dependencies-0-0f766e)
![pruebas: 25](https://img.shields.io/badge/tests-25_passing-0f766e)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18565/badge)](https://www.bestpractices.dev/projects/18565)

</div>

> [!IMPORTANT]
> **Hallazgo.** En la carpeta de ejemplo [`examples/demo-project`](examples/demo-project), **9 archivos** en disco (5.551 bytes)
> pasan a ser **5 archivos** en una salida de 75 líneas y 1.915 bytes; los otros 4 se omiten por las reglas predeterminadas, y el archivo
> de datos conserva **10 de sus 30 líneas**. La herramienta importa **0** paquetes de terceros y funciona en **Python 3.10 a 3.15**,
> con salida idéntica byte a byte en todos; Python 3.8 y 3.9 fallan en la importación. Medido el 2026-12-22 por
> `scripts/measure_demo.py` y `scripts/freeze_measurements.py`.

> [!WARNING]
> **No es un detector de secretos, y la redirección a la carpeta escaneada no se excluye.** Un archivo `.pem` se imprime por defecto, el propio `.llmignore` se imprime
> y se sigue un enlace simbólico a un archivo fuera de la carpeta: incluya los archivos privados en `.llmignore` y lea la salida antes de pegarla en cualquier sitio. Si escribe la salida en la carpeta que escanea
> (`... > context.txt`), el archivo aparece en su propio árbol y en su propio bloque, y puede contener además una copia de lo que ya se había escrito en él: en la prueba de
> `scripts/freeze_measurements.py` la contuvo en Python 3.10 a 3.13 y, en 3.14 y 3.15, solo con `python3 -u` (macOS, 2026-12-22); el resultado depende del búfer de salida y del tamaño de los archivos.
> Escriba la salida fuera de la carpeta, o ponga el nombre del archivo en `.llmignore`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="0 paquetes de terceros que importa la herramienta; sus 4 imports son todos de la biblioteca estándar; 3.10+ Python más antiguo que ejecuta la herramienta; las versiones 3.8 y 3.9 fallan en la importación; 5/9 archivos de ejemplo que llegan a la salida; se omiten ocultos, node_modules/, coverage/ y .svg; 10/30 líneas de data/events.csv en la salida; .csv, .log, .tsv, .jsonl y .sql conservan como máximo 10 líneas" src="assets/brand/cards-es-light.svg" width="100%">
</picture>

**Artículo:** ninguno. `repo2llm` es software, no el complemento de un estudio; el registro citable es el DOI de Zenodo, en [Cómo citar](#cómo-citar).

`repo2llm` recorre la carpeta de un proyecto, imprime un árbol de carpetas dibujado con caracteres de dibujo de líneas y luego imprime el contenido de cada archivo, todo en un solo texto, para el portapapeles o para una conversación con un modelo de lenguaje.

## Qué aporta este repositorio

1. **Un texto, en orden reproducible.** Primero el árbol y después cada archivo bajo un encabezado `FILE: <ruta relativa>`. El árbol lista las carpetas antes que los archivos y el contenido lista los archivos de una carpeta antes que sus subcarpetas, cada parte ordenada por nombre: el orden se repite, pero no es el mismo en las dos partes. La salida de la carpeta de ejemplo es idéntica byte a byte en todo Python de 3.10 a 3.15 que ejecuta la herramienta.
2. **Valores predeterminados que se pueden leer.** Se omiten 18 nombres de carpeta, 7 nombres de archivo y 26 extensiones, y también los archivos ocultos (salvo `.llmignore` y `.llmignore.example`, que se imprimen); los archivos de 5 tipos de datos y de registro (`.csv`, `.log`, `.tsv`, `.jsonl`, `.sql`) conservan como máximo las primeras 10 líneas. Un archivo `.llmignore` en la carpeta escaneada añade reglas.
3. **Números que se reconstruyen.** `python3 scripts/measure_demo.py` regenera `data/demo-measurements.json`, `python3 assets/brand/make_brand.py` redibuja el arte a partir de él, y 25 pruebas fallan cuando una figura, un número, la salida esperada de abajo o la estructura de una traducción se desvía.

## Véalo funcionar

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/demo-dark.gif">
  <img alt="Grabación de terminal: las primeras 24 líneas de lo que imprime python3 src/contextizer.py examples/demo-project y, después, el recuento de líneas y de bytes de la salida completa con wc" src="assets/demo/demo-light.gif" width="760">
</picture>
</p>

## De un vistazo

| | |
|---|---|
| Ejecución | un archivo, `src/contextizer.py`; solo biblioteca estándar (4 imports: `argparse`, `os`, `pathlib`, `sys`) |
| Python | 3.10 a 3.15 (8 intérpretes probados, 3.8 a 3.15); 3.8 y 3.9 fallan en la importación |
| Entrada | cualquier carpeta local |
| Salida | un árbol de carpetas y luego cada archivo bajo un encabezado `FILE:`, por la salida estándar |
| Reglas predeterminadas | 18 nombres de carpeta, 7 nombres de archivo, 26 extensiones, archivos ocultos (salvo `.llmignore` y su ejemplo) |
| Truncamiento | 5 tipos de archivo conservan como máximo 10 líneas; el aviso de corte se imprime incluso para un archivo más corto |
| Configuración | un `.llmignore` opcional en la carpeta escaneada |
| Pruebas | 25 (`python3 -m pytest -q`) |

## Inicio rápido

```bash
git clone https://github.com/ulissesflores/repo2llm.git
cd repo2llm
python3 src/contextizer.py examples/demo-project
```

Salida esperada, las primeras 42 de 75 líneas (el resto imprime los tres archivos incluidos que faltan):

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

Para escanear su propio proyecto, pase su ruta y escriba la salida fuera de él; para el portapapeles, use una tubería (`| pbcopy` en macOS):

```bash
python3 src/contextizer.py /ruta/al/proyecto > /tmp/context.txt
```

### `.llmignore`

Cree un archivo `.llmignore` en la raíz del proyecto que escanea. La sintaxis es mínima a propósito, y `.llmignore.example` sirve de plantilla:

- `nombre/` ignora una carpeta por su nombre, a cualquier profundidad;
- `*.ext` ignora una extensión, escrita en minúsculas y con un punto (`*.KEY` y `*.tar.zz` no coinciden con nada);
- `archivo` ignora un nombre de archivo exacto, a cualquier profundidad; no hay comodín en un nombre (`secret-*.txt` solo coincide con un archivo que se llame literalmente así).

```txt
# carpetas, por nombre
dist/
# extensiones
*.pem
*.key
# nombres de archivo exactos
context.txt
```

## Resultados

Cada archivo de la carpeta de ejemplo, medido el 2026-12-22 (`tests/test_brand_numbers.py` comprueba cada fila contra la carpeta):

| Archivo | Bytes | En la salida |
|---|---:|---|
| `.editorconfig` | 12 | ✗ omitido: archivo oculto |
| `README.md` | 87 | ✓ incluido |
| `coverage/summary.txt` | 1.891 | ✗ omitido: nombre de carpeta ignorado |
| `data/events.csv` | 468 | ✓ incluido, truncado en 10 líneas |
| `docs/diagram.svg` | 184 | ✗ omitido: extensión ignorada |
| `docs/notes.md` | 87 | ✓ incluido |
| `node_modules/left-pad/index.js` | 2.477 | ✗ omitido: nombre de carpeta ignorado |
| `src/greet.js` | 179 | ✓ incluido |
| `src/index.js` | 166 | ✓ incluido |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Carpeta de ejemplo: bytes en disco frente a bytes en la salida: Todos los archivos de la carpeta de ejemplo 5.551; Archivos que llegan a la salida, antes del corte 987; La salida en sí, con árbol y separadores 1.915" src="assets/brand/chart-es-light.svg" width="100%">
</picture>

La salida (1.915 bytes) es menor que la carpeta (5.551 bytes) porque deja fuera los cuatro archivos omitidos y las líneas cortadas del archivo de datos, y mayor que los archivos que imprime antes del corte (987 bytes) porque añade el árbol y un encabezado por archivo. No se midió aquí cómo escala esto en un repositorio real.

## Qué se afirma y qué no

| Afirmado (y probado) | No afirmado |
|---|---|
| La herramienta imprime un árbol y luego cada archivo, en orden reproducible; en la carpeta de ejemplo la salida es idéntica byte a byte en Python 3.10 a 3.15 | Salida idéntica en otros sistemas operativos o sistemas de archivos (solo se midió macOS), ni el mismo orden en el árbol y en el contenido |
| La herramienta importa 0 paquetes fuera de la biblioteca estándar | Que no tenga defectos: las 25 pruebas comprueban los ejemplos que contienen, y la prueba de redirección existente no detecta el comportamiento descrito abajo |
| Funciona en Python 3.10 a 3.15 y falla en la importación en las versiones 3.8 y 3.9 (fechado el 2026-12-22, `data/frozen-measurements.json`) | Compatibilidad con Python anterior a 3.10 |
| Se omiten los archivos ocultos (salvo `.llmignore` y su ejemplo), los nombres de carpeta y las extensiones de la lista; el archivo de datos conserva 10 líneas | Detección de secretos, recuento de tokens, lectura de `.gitignore`, comodines en los nombres de `.llmignore`, reglas de extensión con mayúsculas o más de un punto, restricción de los enlaces simbólicos a la carpeta (un enlace a un archivo fuera de la carpeta se imprime), un límite de tamaño para archivos fuera de los tipos cortados, ni un aviso de corte correcto para un archivo corto: un archivo `.pem` se imprime si no lo incluye en la lista |
| Con la salida redirigida a la carpeta escaneada, el archivo aparece en su propio árbol y en su propio bloque; las dos soluciones de `.llmignore` y de la salida fuera de la carpeta se probaron y funcionan | La exclusión que describe el [ADR 0002](docs/adr/0002-output-safety-self-inclusion.md): en macOS no ocurre, en ninguno de los intérpretes probados; que el archivo contenga además una copia de su propia salida depende del búfer y del tamaño de los archivos |
| Tamaños de la carpeta de ejemplo y de su salida | Velocidad, memoria o tamaño de la salida en un repositorio real, ni comparación alguna con otras herramientas |

## Integridad

Este repositorio no tiene cadena de hashes ni manifiesto firmado, y no afirma tenerlos. Lo que usted mismo puede comprobar:

```bash
python3 scripts/measure_demo.py      # reescribe data/demo-measurements.json
python3 assets/brand/make_brand.py   # redibuja assets/brand/*.svg y facts.json
git status --short assets data       # no imprime nada cuando el arte y los datos versionados están al día
python3 -m pytest -q                 # 25 pruebas (pip install pytest)
```

- Las versiones de Python y la prueba de redirección son un registro fechado, `data/frozen-measurements.json` (macOS, arm64, 2026-12-22). `python3 scripts/freeze_measurements.py` imprime un registro del mismo formato para su máquina (necesita `uv` y los intérpretes; `--write` sustituye el archivo versionado).
- El registro de software archivado es el DOI de Zenodo, en [Cómo citar](#cómo-citar).

## Estructura

```text
src/contextizer.py               la herramienta: un archivo, solo biblioteca estándar
examples/demo-project/           la carpeta detrás de los números de archivos, de corte y de tamaño de la salida
scripts/measure_demo.py          mide la herramienta en la carpeta de ejemplo -> data/demo-measurements.json
scripts/freeze_measurements.py   registro fechado de las versiones de Python y de la prueba de redirección
data/                            archivos de medición y la lista de registros de Zenodo
assets/brand/                    arte del README dibujado por código (make_brand.py) y la marca del laboratorio
assets/demo/                     grabaciones de terminal de la ejecución de ejemplo
tests/                           comportamiento de la herramienta y números del README
docs/adr/                        decisiones de arquitectura
docs/community/                  textos de contribución y de conducta en cuatro idiomas más
.github/                         CI, CodeQL, Scorecard, Dependabot y plantillas de issue y de pull request
```

## Contribuir, seguridad, licencia

[Cómo contribuir](docs/community/CONTRIBUTING.es.md) · [Código de Conducta](docs/community/CODE_OF_CONDUCT.es.md) · [SECURITY.md](SECURITY.md) (en inglés; informe las vulnerabilidades en privado) · código y arte del README bajo [Apache-2.0](LICENSE); consulte el [`NOTICE`](NOTICE) para la marca del laboratorio, que está reservada.

## Autoría

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Cómo citar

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

El DOI anterior es el registro de Zenodo de la versión `v0.1.1`, que lleva el título "LLM Contextizer", el nombre anterior de este proyecto. El 2026-12-22, el DOI de concepto `10.5281/zenodo.18343437` listaba dos registros rotulados `v0.1.1`: `10.5281/zenodo.18343438`, citado aquí y en `CITATION.cff`, y el más nuevo, `10.5281/zenodo.18343563` ([lista de registros](data/zenodo-records-2026-12-22.json)). Los archivos [`CITATION.cff`](CITATION.cff) y [`codemeta.json`](codemeta.json) indican la versión del repositorio, 0.1.8.

## Referencias

- Decisiones de arquitectura: [0001, cero dependencias](docs/adr/0001-zero-dependencies.md); [0002, seguridad de la salida](docs/adr/0002-output-safety-self-inclusion.md); [0003, archivos de la comunidad](docs/adr/0003-community-health-files-and-a-private-conduct-channel.md); [0004, arte del README y cinco idiomas](docs/adr/0004-readme-art-and-five-languages.md).
- Documentación de Python: [`os.walk`](https://docs.python.org/3/library/os.html#os.walk) y [`pathlib`](https://docs.python.org/3/library/pathlib.html), la función y el módulo de rutas que la herramienta usa para recorrer una carpeta.
