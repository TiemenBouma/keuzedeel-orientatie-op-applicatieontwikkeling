set -e
python voorlezen/proef/klussen.py /tmp/k.json module-1/index module-1/blok-1 module-1/blok-2 module-1/blok-3 module-1/blok-4
python voorlezen/proef/controle.py /tmp/k.json voorlezen/proef/uitslag-5.json large-v3-turbo
