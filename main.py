import json, posix
fn, = posix.listdir('/input')
hdr, *rows = open('/input/' + fn)
keys = hdr[:-1].split('.')
out = open('/output/' + fn[:-2] + 'out', 'w')
for row in rows:
    cur = json.loads(row)
    try:
        for key in keys: cur = cur.get(key)
    except: cur = None
    print(json.dumps(cur, separators=',:', ensure_ascii=0), file=out)
