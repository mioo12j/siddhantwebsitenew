#!/bin/bash
# Final frames, resumable. Main book (desktop, phone) then the four real books. Two workers, low priority.
S=/tmp/claude-0/s/181525704906/scratchpad; for d in snap snapb; do cd $S/$d; for f in armies.json soldier.json shivaji.json pilot.json ground.json anek.ttf nsd.ttf; do ln -sfn ../pop/$f $f; done; ln -sfn ../pop/tex tex; done
PY=$S/bl/bin/python
w(){ cd $S/snap; nice -n 12 $PY -u scene.py --fmt desk --mod $1/2 --res 1440x900 --spp 9 --threads 2 --out ../frames/desk 2>&1 | grep --line-buffered 'T='; nice -n 12 $PY -u scene.py --fmt phone --mod $1/2 --res 720x1280 --spp 9 --threads 2 --out ../frames/phone 2>&1 | grep --line-buffered 'T='
 cd $S/snapb; for k in gale varunah sky armies; do nice -n 12 $PY -u books.py $k --mod $1/2 --res 1440x960 --spp 9 --threads 2 --out ../frames/$k 2>&1 | grep --line-buffered 'T='; done; }
w 0 > $S/frames/log0 & w 1 > $S/frames/log1 & wait; echo done
