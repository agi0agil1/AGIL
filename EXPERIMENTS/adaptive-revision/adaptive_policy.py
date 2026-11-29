import random,heapq,json

def cases(start,stop):
 for seed in range(start,stop):
  for rate in (.01,.05,.2,.5):
   r=random.Random(seed);n=200;p=[[] if i<20 else r.sample(range(i),2) for i in range(n)];ch=[[] for _ in p]
   for i,ps in enumerate(p):
    for j in ps:ch[j].append(i)
   b=[r.randrange(7) for _ in p];changed=r.sample(range(n),round(n*rate));new=b.copy()
   for i in changed:new[i]=(new[i]+1)%7
   def full(b):
    v=[]
    for i,ps in enumerate(p):v.append((b[i]+sum(v[j] for j in ps))%7)
    return v
   old=full(b);v=old.copy();q=changed.copy();heapq.heapify(q);pending=set(q);a=e=0
   while q:
    i=heapq.heappop(q);pending.remove(i);a+=1;v[i]=(new[i]+sum(v[j] for j in p[i]))%7
    if v[i]!=old[i]:
     for j in ch[i]:
      e+=1
      if j not in pending:pending.add(j);heapq.heappush(q,j)
   assert v==full(new)
   yield rate,n,a,e

def run():
 dev=list(cases(0,50));test=list(cases(1000,1050));out=[]
 for w in (.1,.5,1.):
  def cost(x):return x[2]*(1+w)+x[3]*w
  def score(data,t):return sum(cost(x) if x[0]<=t else x[1] for x in data)
  t=min((0,.01,.05,.2,.5),key=lambda t:score(dev,t))
  out.append(dict(weight=w,threshold=t,full=score(test,0),index=score(test,.5),adaptive=score(test,t)+len(test)*w,oracle=sum(min(x[1],cost(x)) for x in test)))
 return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
