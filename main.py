import json, posix
fn, = posix.listdir('/input')
p,*r=open('/input/'+fn)
w=open('/output/'+fn[:-2]+'out','w')
for x in r:
 x=json.loads(x)
 try:
  for k in p[:-1].split('.'):x=x.get(k)
 except:x=None
 print(json.dumps(x,separators=',:',ensure_ascii=0),file=w)
