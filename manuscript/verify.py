from itertools import combinations
from collections import Counter
E = [(i,i+1) for i in range(10)] + [(1,10),(2,7),(3,9),(6,10)]
V = range(len(E))
A = [(i,j) for i,j in combinations(V,2) if set(E[i]) & set(E[j])]
N = [{j for j in V if (min(i,j),max(i,j)) in A} for i in V]
def stable(S):
    return not any(i in S and j in S for i,j in A)
assert max(map(len,N)) == 4
assert not any(stable(T) for n in N for T in combinations(n,3))
def forest(S):
    p = list(V)
    def root(i):
        while i != p[i]:
            i = p[i]
        return i
    for i,j in A:
        if i in S or j in S: continue
        a,b = root(i),root(j)
        if a == b: return False
        p[a] = b
    return True
def bipartite(S):
    colors = {}
    for i in V:
        if i in colors or i in S: continue
        colors[i] = 0
        todo = [i]
        while todo:
            j = todo.pop()
            for k in N[j]-S:
                if k not in colors:
                    colors[k] = 1-colors[j]
                    todo.append(k)
                if colors[k] == colors[j]: return False
    return True
for test in [forest,bipartite]:
    allsets,ind = Counter(),Counter()
    for mask in range(1<<len(V)):
        S = {i for i in V if mask>>i & 1}
        if test(S):
            allsets[len(S)] += 1
            if stable(S): ind[len(S)] += 1
    print(test.__name__,sorted(allsets.items()),sorted(ind.items()))
assert forest({10,11,12,13}) and forest({0,2,4,6,9}) and stable({0,2,4,6,9})
assert bipartite({0,2,6,9}) and stable({0,2,6,9})
from itertools import combinations
def check(V,E,r):
 N=[set() for i in range(V)]
 for i,j in E:N[i].add(j);N[j].add(i)
 def independent(S): return all(N[i].isdisjoint(S) for i in S)
 assert not any(independent(set(s)) for A in N for s in combinations(A,r))
 def feedback(S):
  U=set(range(V))-S
  while U:
   i=next((j for j in U if len(N[j]&U)<2),None)
   if i==None:return False
   U.remove(i)
  return True
 m=im=V;big=0
 for k in range(V+1):
  for s in combinations(range(V),k):
   S=set(s)
   if not feedback(S):continue
   m=min(m,k)
   if independent(S):
    im=min(im,k)
    if all(not feedback(S-{x}) for x in S):big=max(big,k)
 return m,im,big
for r in range(3,7):
 p=r-1
 E=[e for i in range(1,p+1) for e in [(0,i),(0,p+i),(i,p+i)]]
 E +=[e for i in range(1,p) for e in [(i,2*p+i),(i+1,2*p+i)]]
 print('fan',r,check(3*p,E,r),flush=True)
for r in range(3,5):
 p=r-2
 E=[(0,1),(1,2),(0,2)]
 for t in range(3):
  for i in range(p):
   a=3+2*(p*t+i)
   E.extend([(t,a),(t,a+1),(a,a+1)])
 print('triangle',r,check(3+6*p,E,r),flush=True)
