set -e
python voorlezen/proef/klussen.py /tmp/k.json module-1/index module-1/blok-1 module-1/blok-2
python voorlezen/proef/controle.py /tmp/k.json voorlezen/proef/uitslag-1.json
