#!/usr/bin/env python3
"""Append verified candidates to plans/candidate_reserve.json (outreach_rules.md section 73).
Usage: reserve_add.py <rows.tsv> [--dry]
TSV columns (tab): type(invite|message|inmail) nickname ln_member_id name headline location degree source note
Only rows that pass are added as status 'ready' with verified_at=now:
 - location text must be Sjaelland/Hovedstaden (Capital Region, Region Zealand, Copenhagen, Roskilde, ...)
 - degree must match type (invite = 2nd/3rd, message = 1st)
 - nickname not already in the reserve, rejected.json, or pending_proposals person_key
 - Royal Unibrew / Dagrofa headlines refused
The caller must already have done the live 14-day dialog check (conversations) for message rows."""
import sys,json,os,datetime,re
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
RF=os.path.join(B,'plans','candidate_reserve.json')
GEO=re.compile(r'capital region|region zealand|copenhagen|k.benhavn|roskilde|helsing|hiller|frederiksberg|gentofte|farum|h.rsholm|sj.lland|lyngby|ballerup|n.stved|k.ge|slagelse',re.I)
BLOCK=re.compile(r'royal unibrew|dagrofa',re.I)
a=[x for x in sys.argv[1:] if not x.startswith('--')]; dry='--dry' in sys.argv
d=json.load(open(RF)) if os.path.exists(RF) else {"candidates":[]}
have={c['nickname'].lower() for c in d['candidates']}
rej=set()
try:
    for r in json.load(open(os.path.join(B,'rejected.json'))).get('rejected',[]):
        rej.add(str(r.get('profile_or_urn') or '').lower()); rej.add(str(r.get('name') or '').lower())
except Exception: pass
try: pend={i['person_key'].lower() for i in json.load(open(os.path.join(B,'plans','pending_proposals.json')))['items'] if i['status'] in ('open','approved')}
except Exception: pend=set()
now=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'); add=0; skip=[]
for ln in open(a[0],encoding='utf-8'):
    if not ln.strip() or ln.startswith('#'): continue
    t,nick,mid,name,head,loc,deg,src,note=(ln.rstrip('\n').split('\t')+['']*9)[:9]
    why=None
    if nick.lower() in have: why='duplicate'
    elif nick.lower() in pend or name.lower() in rej or nick.lower() in rej: why='registry/rejected'
    elif not GEO.search(loc): why='geo'
    elif BLOCK.search(head+' '+note): why='blocked employer'
    elif t=='invite' and deg not in ('2nd','3rd'): why='degree'
    elif t=='message' and deg!='1st': why='degree'
    if why: skip.append((nick,why)); continue
    d['candidates'].append({"id":"R-"+nick,"name":name,"ln_id":None,"nickname":nick,"ln_member_id":mid,"type":t,"status":"ready","signal":head,"location":loc,"degree":deg,"source":src,"note":note,"verified_at":now}); have.add(nick.lower()); add+=1
d['updated']=now
if not dry: json.dump(d,open(RF,'w'),ensure_ascii=False,indent=1)
print("added %d, skipped %d %s"%(add,len(skip),skip))
