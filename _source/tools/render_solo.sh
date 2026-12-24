#!/bin/bash
S=/tmp/claude-0/s/181525704906/scratchpad; cp $S/pop/solo.py $S/snapb/solo.py; cd $S/snapb; PY=$S/bl/bin/python
w(){ for j in "walk 800x672" "look 800x672" "theatre 1000x840" "peacock 1200x1000" "globe 1000x840"; do set -- $j $1; nice -n 4 $PY -u solo.py $1 --mod $W/2 --res $2 --spp 12 --threads 1 --out ../frames/$1 2>&1 | grep --line-buffered ' s$'; done; }
W=0 w > $S/frames/solo0 & W=1 w > $S/frames/solo1 & wait; echo solo done
