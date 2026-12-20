import json
import os

fname = os.listdir('/input')[0]
with open('/input/' + fname, encoding='utf-8') as fin:
    first = fin.readline()
    keys = first.rstrip('\n').split('.')
    with open('/output/' + fname[:-2] + 'out', 'w', encoding='utf-8') as fout:
        for line in fin:
            val = json.loads(line)
            for key in keys:
                if type(val) is dict and key in val:
                    val = val[key]
                else:
                    val = None
                    break
            fout.write(json.dumps(val, ensure_ascii=False, separators=(',', ':')) + '\n')
