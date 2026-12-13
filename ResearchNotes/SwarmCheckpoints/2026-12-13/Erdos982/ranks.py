"""Necessary rank conditions for a hypothetical bad convex polygon.
All vertex labels are CCW. Edges of the three cap chains have lengths a,b,c
in boundary steps, including the last step to each support.
"""
from itertools import combinations,permutations
import subprocess,time,sys

def splits(n):
    for a in range(n//2-1,0,-1):
        for b in range(a,0,-1):
            c=n-a-b
            if 0<c<=b:
                yield (a,b,c)

class Formula:
    def __init__(self,steps,ranks=None,rules='CBPTR'):
        self.steps=steps
        a,b,c=steps
        self.n=n=a+b+c
        self.K=K=ranks or n//2-1
        self.clauses=[]
        self.index={}
        add=self.add
        v=self.var
        V=range(n)
        self.support=(0,a,a+b)
        arcs=self.arc
        # At each pin threshold H(p,x,h) = [d(p,x) has 1-based rank > h].
        H=self.H
        L=self.L
        for p,x in permutations(V,2):
            for h in range(1,K-1): add(-H(p,x,h+1),H(p,x,h))
        for p,x,y in permutations(V,3):
            l=L(p,x,y)
            add(-l,H(p,y,1))
            add(-l,-H(p,x,K-1))
            for h in range(1,K-1):
                add(-l,-H(p,x,h),H(p,y,h+1))
            for h in range(1,K):
                add(l,H(p,x,h),-H(p,y,h))
        if 'C' in rules:
            for i,p in enumerate(self.support):
                q=self.support[(i+1)%3]
                for x,y,z in combinations([p]+arcs(p,q)+[q],3):
                    add(L(x,y,z))
                    add(L(z,y,x))
        if 'B' in rules:
            for x,y in permutations(V,2):
                path=arcs(x,y)
                for p,q in zip(path,path[1:]):
                    add(L(p,x,y),L(q,y,x))
        if 'T' in rules:
            # Transitivity in each triangle, including the equal cases.
            for x,y,z in permutations(V,3):
                add(L(x,z,y),L(z,y,x),-L(y,z,x))
                add(-L(x,y,z),L(z,y,x),L(y,x,z))
                add(L(x,z,y),-L(z,x,y),L(y,x,z))
        if 'P' in rules:
            for o in V:
                for p,x,y in combinations(arcs(o,o),3):
                    for q,t in [(p,y),(y,p)]:
                        add(L(o,x,t),L(o,t,x),L(q,x,t))
                        add(L(o,x,q),-L(o,x,t),L(q,x,t))
        if 'R' in rules:
            for o,e,f in permutations(self.support):
                step=1 if e in arcs(o,f) else -1
                for z in arcs(o,e,step):
                    for t in arcs(e,f,step):
                        add(L(o,e,t),L(o,f,t),L(o,z,t),L(e,z,t))
        self.extra(rules)
    def extra(self,rules):
        pass
    def var(self,*key):
        return self.index.setdefault(key,len(self.index)+1)
    def H(self,p,x,h):return self.var("H",p,x,h)
    def L(self,p,x,y):return self.var("L",p,x,y)
    def arc(self,x,y,s=1):
        n=self.n
        return [(x+s*i)%n for i in range(1, (s*(y-x))%n or n)]
    def add(self,*c):self.clauses.append(c)
    def dimacs(self):
        return ('p cnf %d %d\n'%(len(self.index),len(self.clauses))+''.join(' '.join(map(str,c))+' 0\n' for c in self.clauses)).encode()
    def output(self,answer):
        true=set()
        for line in answer.splitlines():
            if line.startswith('v '): true.update(map(int,line[2:].split()))
        for i in range(self.n):
            print('%2d'%i,' '.join(' .' if j==i else '%2d'%(1+sum(self.H(i,j,h) in true for h in range(1,self.K))) for j in range(self.n)))
    def test(self,limit,solver='cadical'):
        inp=self.dimacs()
        cmd={'cadical':['cadical','-q','-t',str(limit)],'kissat':['kissat','-q','--time='+str(limit)]}[solver]
        t=time.monotonic()
        r=subprocess.run(cmd,input=inp,stdout=subprocess.PIPE,timeout=limit+4)
        print(self.steps,len(self.index),len(self.clauses),r.returncode,round(time.monotonic()-t,3),flush=True)
        if r.returncode==10:self.output(r.stdout.decode())

if __name__=='__main__':
    form=sys.argv[1]
    cases=list(splits(int(form))) if ',' not in form else [tuple(map(int,form.split(',')))]
    for st in cases:
        F=Formula(st,rules=sys.argv[2])
        F.test(int(sys.argv[3]),sys.argv[4] if len(sys.argv)>4 else 'cadical')
