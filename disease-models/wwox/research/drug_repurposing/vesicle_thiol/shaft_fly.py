"""Independent read end, same fragments. Never merge arm sizes or treat ends as replicates."""
from tools_vt import *
import fly_fetch,fly_keys,fly_result
def main(d,folder,program,phase):
    assert folder.name=='mates'
    fly_keys.panel+='Vha14-1 Vha14-2 Vha36-1 Vha36-2 Vha36-3'.split()
    fly_keys.keys=fly_result.keys=lambda d,letters:fly_fetch.keys(d,letters,2)
    fly_result.write=fly_keys.write=lambda f,h,rows:write('mate_'+f,h.replace(' r1 ',' r2 '),rows)
    if phase=='prepare':
        fly_keys.prepare(d,folder,program)
    elif phase=='FG':
        fly_fetch.fetch(d,folder,'FG',2)
        fly_keys.count(d,folder,program,'FG')
        fly_result.summarize(d,folder,'FG')
    else:
        assert phase=='summary'
        fly_result.summarize(d,folder,'FG')
if __name__=='__main__':main(*map(Path,sys.argv[1:4]),sys.argv[4])
