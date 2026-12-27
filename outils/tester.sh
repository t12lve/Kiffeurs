#!/bin/sh
# Tests hors jeu du mod. Usage : sh outils/tester.sh
cd "$(dirname "$0")/.." || exit 2
V=_ref/vise
"$V/build/hosts/mod-test/Release/vise-mod-test.exe" mod/kiffeurs --lib "$V/scripts/lib" --natives "$V/profiles/natives.1.0.2.1.json" "$@"
