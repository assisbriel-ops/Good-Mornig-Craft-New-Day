#!/bin/sh
# Refaz tudo. uso: sh montar.sh <pasta pacote/> <bedrock-samples> <saida>   (precisa de numpy, scipy e Pillow)
D=$(dirname "$0"); python3 "$D/materiais.py" "$1" "$2" "$3" && python3 "$D/luzes.py" "$1" "$2" "$3" && python3 "$D/conferir.py" "$1" "$3"
