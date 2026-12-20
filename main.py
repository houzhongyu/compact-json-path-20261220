import os
from json import *
T, = os.listdir('/input')
line,*t = open('/input/'+T)
s = open('/output/'+T[:-2]+'out','a')
for n in t:
    t=loads(n)
    try:
        for n in line.strip().split('.'): t=t.get(n)
    except: t=None
    print(dumps(t, separators=',:', ensure_ascii=0), file=s)