import json, sys, random, time
from ortools.sat.python import cp_model
q=7; m=int(sys.argv[1]); seed=int(sys.argv[2]) if len(sys.argv)>2 else 1
pts=[]
for x in range(q):
 for y in range(q):
  for z in range(q):
   if x==y==z==0: continue
   v=(x,y,z)
   for c in v:
    if c:
     inv=pow(c,-1,q); v=tuple((t*inv)%q for t in v); break
   if v not in pts: pts.append(v)
lines=[[i for i,p in enumerate(pts) if (a[0]*p[0]+a[1]*p[1]+a[2]*p[2])%q==0] for a in pts]
line_sets=[set(L) for L in lines]
point_lines=[0]*57
for i,L in enumerate(lines):
    for p in L: point_lines[p]|=1<<i

def find_cover(mask,rng,noise=0.0,node_cap=100000):
    seen=set(); nodes=[0]; capped=[False]
    def rec(unc,depth,S):
        if unc==0: return tuple(sorted(S))
        if depth>=7: return None
        nodes[0]+=1
        if nodes[0]>node_cap: capped[0]=True; return None
        if (unc,depth) in seen: return None
        i=(unc & -unc).bit_length()-1
        cand=list(lines[i])
        cand.sort(key=lambda p: -(bin(unc & point_lines[p]).count('1') + (rng.random()*noise if noise else 0)))
        for p in cand:
            r=rec(unc & ~point_lines[p],depth+1,S+[p])
            if r is not None: return r
            if capped[0]: return None
        seen.add((unc,depth)); return None
    r=rec(mask,0,[])
    return r,capped[0],nodes[0]

covers=set(); t0=time.time(); rng=random.Random(seed)
for it in range(500):
    model=cp_model.CpModel(); y=[model.NewBoolVar(f"y{i}") for i in range(57)]
    model.Add(sum(y)==m); model.Add(y[0]==1)
    for p in range(57):
        deg=sum(y[i] for i in range(57) if p in line_sets[i])
        model.Add(deg<=6); model.Add(deg>=2)
    for S in covers:
        ss=set(S)
        model.Add(sum(y[i] for i in range(57) if not (ss & line_sets[i]))>=1)
    solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=10; solver.parameters.num_search_workers=2; solver.parameters.random_seed=seed*100+it
    st=solver.Solve(model)
    print(it,"covers",len(covers),solver.StatusName(st),round(time.time()-t0,1),flush=True)
    if st not in (cp_model.OPTIMAL,cp_model.FEASIBLE): print("STOP",solver.StatusName(st)); break
    chosen=[i for i in range(57) if solver.Value(y[i])]
    mask=0
    for i in chosen: mask|=1<<i
    cov,cap,nodes=find_cover(mask,rng,noise=0)
    print(" chosen",chosen,"cover",cov,"cap",cap,"nodes",nodes,flush=True)
    if cov is None and not cap:
        print("FOUND PROVEN",chosen)
        open(f"plane_q7_m{m}_proven.json","w").write(json.dumps({"q":7,"m":m,"lines":chosen,"line_points":[lines[i] for i in chosen],"points":pts}))
        break
    if cov is None and cap:
        print("UNKNOWN candidate, exact check with larger cap")
        cov2,cap2,nodes2=find_cover(mask,rng,noise=0,node_cap=5000000)
        print(" exact",cov2,cap2,nodes2,flush=True)
        if cov2 is None and not cap2:
            print("FOUND PROVEN",chosen)
            open(f"plane_q7_m{m}_proven.json","w").write(json.dumps({"q":7,"m":m,"lines":chosen,"line_points":[lines[i] for i in chosen],"points":pts}))
            break
        cov=cov2
    new={cov}
    for att in range(40):
        c,cp,_=find_cover(mask,rng,noise=3.0,node_cap=20000)
        if c: new.add(c)
    before=len(covers); covers.update(new)
    print(" added",len(covers)-before,"total",len(covers),flush=True)
    json.dump(sorted(covers),open(f"covers10_m{m}_seed{seed}.json","w"))
