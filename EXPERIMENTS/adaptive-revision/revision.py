import random, json, heapq

def run():
    rows=[]
    for rate in (.01,.05,.2,.5):
        totals=dict(full=0,scan=0,scan_checks=0,index=0,edge_visits=0,queue_pushes=0)
        for seed in range(50):
            rng=random.Random(seed); n=200
            parents=[[] if i<20 else rng.sample(range(i),2) for i in range(n)]
            children=[[] for _ in range(n)]
            for i,ps in enumerate(parents):
                for p in ps: children[p].append(i)
            bias=[rng.randrange(7) for _ in range(n)]
            def full(b):
                v=[]
                for i,ps in enumerate(parents): v.append((b[i]+sum(v[p] for p in ps))%7)
                return v
            old=full(bias); new=bias.copy()
            changed=rng.sample(range(n),round(n*rate))
            for i in changed: new[i]=(new[i]+1)%7
            expected=full(new); totals['full']+=n
            v=old.copy()
            for i,ps in enumerate(parents):
                totals['scan_checks']+=1+len(ps)
                if new[i]!=bias[i] or any(v[p]!=old[p] for p in ps):
                    v[i]=(new[i]+sum(v[p] for p in ps))%7; totals['scan']+=1
            assert v==expected
            v=old.copy(); q=changed.copy(); heapq.heapify(q); pending=set(q)
            totals['queue_pushes']+=len(q)
            while q:
                i=heapq.heappop(q); pending.remove(i)
                v[i]=(new[i]+sum(v[p] for p in parents[i]))%7; totals['index']+=1
                if v[i]!=old[i]:
                    for j in children[i]:
                        totals['edge_visits']+=1
                        if j not in pending:
                            pending.add(j); heapq.heappush(q,j); totals['queue_pushes']+=1
            assert v==expected
        rows.append(dict(rate=rate,**totals))
    return rows
if __name__=='__main__': print(json.dumps(run(),indent=2))
