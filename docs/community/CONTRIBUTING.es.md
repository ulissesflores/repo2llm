<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Cómo contribuir

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Gracias por echar un vistazo. Esta es una pequeña herramienta de línea de comandos (`src/contextizer.py`) que imprime el árbol de directorios y el contenido de una base de código como un solo bloque de texto para un modelo de lenguaje. No tiene dependencias fuera de la biblioteca estándar de Python.

## Configuración

```bash
python3 src/contextizer.py --help
```

## Bienvenido

Un reporte de bug con el comando que ejecutaste, lo que esperabas y lo que pasó; un tipo de archivo o un patrón de exclusión que la herramienta maneja mal; un error de documentación. Una funcionalidad nueva: abre una issue primero, para que el alcance siga siendo pequeño.

## Reglas

1. **Mantenla sin dependencias.** Un cambio que añada una dependencia de ejecución no se acepta.
2. **Las versiones publicadas no se editan.** Las tags `v0.1.0` a `v0.1.8` y la versión archivada son fijas; una corrección va en una nueva versión.
3. **Sin datos privados.** Sin rutas personales, tokens ni direcciones de correo privadas.
4. **Prueba lo que añades.** Una funcionalidad nueva (una opción de línea de comandos, un patrón de exclusión, un tipo de archivo) llega con una prueba en `tests/`, añadida en el mismo pull request; el CI ejecuta la suite en cada pull request.

## Pull requests

Describe qué cambió y por qué en pocas líneas. Mantén los commits pequeños; los mensajes de commit van en inglés, en imperativo, con un título de máximo 50 caracteres. Los cambios llegan a `main` solo mediante un pull request que pase las verificaciones del CI.

Al contribuir, aceptas que tu contribución se licencie bajo Apache-2.0, como se indica en `LICENSE`.

## Seguridad

Reporta las vulnerabilidades de forma privada; consulta `SECURITY.md`.

La participación se rige por el [Código de Conducta](../../CODE_OF_CONDUCT.md).
