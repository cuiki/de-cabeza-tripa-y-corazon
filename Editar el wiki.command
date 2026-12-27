#!/bin/sh
# Doble clic para editar el wiki en tu navegador. Explicación en README.md, «Editarlo en tu computadora».
cd "$(dirname "$0")" || exit 1
if ! command -v python3 >/dev/null 2>&1; then
  echo "Falta Python 3. Pega esta línea, instala lo que te pida y vuelve a abrir este archivo:"
  echo "xcode-select --install"
  exit 1
fi
exec python3 herramientas/editor/editor.py
