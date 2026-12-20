import os
from json import *
fn,=os.listdir('/input')
line,*v=open('/input/'+fn)
o=open('/output/'+fn[:-2]+'out','a')
for k in v:
    v=loads(k)
    try:
        for k in line.strip().split('.'): v=v.get(k)
    except: v=None
    print(dumps(v, separators=',:', ensure_ascii=0), file=o)
