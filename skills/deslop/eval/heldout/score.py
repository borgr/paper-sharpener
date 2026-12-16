import json,sys,collections
key={i:l for i,l,s in json.load(open('blind_key.json'))}
def load(f):
    fl=collections.defaultdict(list); ov={}
    for line in open(f):
        line=line.strip()
        if not line: continue
        o=json.loads(line)
        if 'overall' in o: ov[o['id']]=o
        else: fl[o['id']].append(o)
    return fl,ov
a=[load('apply_1.jsonl'),load('apply_2.jsonl')]
for lab in ['human','ai_raw']:
    ids=[i for i in key if key[i]==lab]
    for k,(fl,ov) in enumerate(a):
        n=sum(len(fl[i]) for i in ids); hit=sum(1 for i in ids if fl[i])
        hol=collections.Counter(ov[i]['overall'] for i in ids if i in ov)
        g=sum(1 for i in ids if i in ov and ov[i]['guess']==('human' if lab=='human' else 'ai'))
        rules=collections.Counter(x['rule'] for i in ids for x in fl[i])
        print(f"{lab:7} ann{k+1}: paras={len(ids)} flagged_paras={hit} flags={n} per_para={n/len(ids):.2f} overall={dict(hol)} guess_acc={g}/{len(ids)} rules={dict(rules)}")
# agreement on paragraph+rule
s1={(i,x['rule']) for i,l in a[0][0].items() for x in l}; s2={(i,x['rule']) for i,l in a[1][0].items() for x in l}
print('para+rule agreement: both',len(s1&s2),'only1',len(s1-s2),'only2',len(s2-s1))
for i in sorted(key):
    print(i,key[i],[x['rule']+':'+x['quote'] for x in a[0][0][i]],'|',[x['rule']+':'+x['quote'] for x in a[1][0][i]])
