import os
from json import *
fn,=os.listdir('/input')
head, *d = open('/input/' + fn)
w = open('/output/' + fn[:-2] + 'out', 'w')
for i in d:
    d = loads(i)
    try:
        for i in head.strip().split('.'): d = d.get(i)
    except: d = None
    print(dumps(d, separators=',:', ensure_ascii=0), file=w)
