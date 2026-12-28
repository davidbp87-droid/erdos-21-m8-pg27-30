#!/usr/bin/env python3
"""Verify the 30-line witness in PG(2,7): 8-uniform, pairwise intersecting,
transversal number exactly 8. Independent DFS cover search + negative controls."""
import json, itertools, sys

def load(path="witness.json"):
    d=json.load(open(path))
    return d, [set(L) for L in d["line_points"]]

def tau_at_most(lines,K):
    # DFS: branch on points of first uncovered line; memo on uncovered mask
    n=len(lines)
    point_lines={}
    for i,L in enumerate(lines):
        for p in L: point_lines[p]=point_lines.get(p,0)|(1<<i)
    seen=set()
    def rec(unc,depth):
        if unc==0: return True
        if depth>=K: return False
        if (unc,depth) in seen: return False
        i=(unc & -unc).bit_length()-1
        cand=sorted(lines[i], key=lambda p:-bin(unc & point_lines[p]).count("1"))
        for p in cand:
            if rec(unc & ~point_lines[p],depth+1): return True
        seen.add((unc,depth)); return False
    return rec((1<<n)-1,0)

def check(lines,expect_tau8=True):
    assert all(len(L)==8 for L in lines), "not 8-uniform"
    assert all(len(a&b)>=1 for a,b in itertools.combinations(lines,2)), "disjoint pair"
    has7=tau_at_most(lines,7)
    has8=tau_at_most(lines,8)
    return has7,has8

def main():
    d,lines=load(sys.argv[1] if len(sys.argv)>1 else "witness.json")
    print("lines:",len(lines),"points used:",len(set().union(*lines)))
    has7,has8=check(lines)
    print("has cover of size <=7:",has7)
    print("has cover of size <=8:",has8)
    assert not has7 and has8, "tau != 8"
    # Negative controls
    # 1. Removing lines must eventually admit a 7-cover (first 10 lines do).
    h7,_=check(lines[:10]); assert h7, "control1 failed"
    print("control1 (10-line subfamily has 7-cover): PASS")
    # 2. A family with a disjoint pair must be rejected.
    bad=[set(range(8)),set(range(8,16))]
    try:
        check(bad); raise SystemExit("control2 failed: disjoint pair accepted")
    except AssertionError:
        print("control2 (disjoint pair rejected): PASS")
    # 3. Mutating one line to a set avoiding a fixed 7-set creates a 7-cover
    #    only if that 7-set hits all other lines; instead use star family:
    star=[set([0]+list(range(1+i*7,8+i*7))) for i in range(5)]
    h7,_=check(star); assert h7, "control3 failed"
    print("control3 (star family has 1-cover): PASS")
    print("PASS tau=8, m =",len(lines))

if __name__=="__main__":
    main()
