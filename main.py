import json,os,re
D=dict(p.split(':')for p in'happy:yay sad:hug tired:nap anxious:calm angry:vent excited:hype lonely:alone bored:game'.split())
W=lambda s:re.findall(r'\w+',s)
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f))
n,m,g,h=c['name'],c['mood'],c['message'],c['history']
U=[x[6:]for x in h if x[:6]=='user: ']
C=[x[11:]for x in h if x[:11]=='companion: ']
S={w.lower()for w in W(g)if len(w)>2}
R=[]
for l in U:
 if any(len(w)>2and w.lower()in S for w in W(l)):
  for w in W(l):
   if w!='I'and w[0].isupper()and w not in R:R.append(w)
r=f"{n}, {D[m]}! "+(' '.join(R)+' 'if R else '')+'always here for you.'
if C and[w.lower()for w in W(r)]==[w.lower()for w in W(C[-1])]:r+=' Again.'
o='/output/'+f[:-3]+'.out'
json.dump({'reply':r,'remember':list(dict.fromkeys(w for w in W(g)if w!='I'and w[0].isupper()))},open(o,'w'))
