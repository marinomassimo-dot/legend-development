"""Public Allen r2.1 20 versus 50 Hz sensitivity. CACHE OUT with the 395 cache."""
import selection395 as s
from pathlib import Path
import sys
# Reuse the scoring procedure directly. Translate its high rate specification and headers.
def main(q,out):
    old=s.selected;old_dump=s.dump
    def choose(t,hz):return old(t,50 if hz==100 else hz)
    def write(path,header,rows):
        if path.name.startswith('opportunity'):
            for r in rows:
                if r[3]==100:r[3]=50
        old_dump(path.with_name('moderate_'+path.name.replace('395','396')),header.replace('100','50'),rows)
    try:
        s.selected=choose;s.dump=write;s.run(q,out)
    finally:s.selected=old;s.dump=old_dump
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
