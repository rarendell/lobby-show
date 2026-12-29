# usage: python3 refresh.py data.json tickets.json count   (tickets.json = list of Desk tickets)
import json,sys
from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
Z=ZoneInfo('America/Chicago');p=sys.argv[1]
d=json.load(open(p));T={t['id']:t for t in json.load(open(sys.argv[2]))}
assert len(T)==int(sys.argv[3]),'ticket count does not match'
before=len(d['days'])
loc=lambda s:datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(Z)
now=datetime.now(Z);today=now.date().isoformat();new={}
start=(max(datetime.fromisoformat(k) for k in d['days'])+timedelta(days=1)).date()
while start.isoformat()<=today:
    new[start.isoformat()]=dict(opened=0,resolved=0,by_hour=[0]*24,channels={},topics={});start+=timedelta(days=1)
for t in T.values():
    topic=(t.get('cf') or {}).get('cf_classification_new') or 'Unclassified'
    if topic=='Spam / Junk': continue
    c=loc(t['createdTime']);x=new[c.date().isoformat()]
    r=int(bool(t.get('closedTime')) and loc(t['closedTime']).date()==c.date())
    x['opened']+=1;x['resolved']+=r;x['by_hour'][c.hour]+=1
    a=x['channels'].setdefault(t['channel'],[0,0]);a[0]+=1;a[1]+=r
    x['topics'][topic]=x['topics'].get(topic,0)+1
d['today']={'date':today,**new.pop(today)}
d['days'].update(new)
old=(now.date()-timedelta(days=365)).isoformat()
d['days']={k:v for k,v in sorted(d['days'].items()) if k>=old}
assert len(d['days'])>=before-10,'history was lost'
recent=(now.date()-timedelta(days=31)).isoformat()
for k,v in d['days'].items():
    if k<recent: v.pop('topics',None);v.pop('resolved',None)
d['updated_at']=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
json.dump(d,open(p,'w'),separators=(',',':'))
print(today,d['today']['opened'],'requests,',d['today']['resolved'],'resolved;',len(d['days']),'days kept')
