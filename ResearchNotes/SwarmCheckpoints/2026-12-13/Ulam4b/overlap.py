"""Bounded experiments for overlap of reflected solutions of the odd recurrence."""
import subprocess, itertools, time

def delays(b,four=False):
    return (2,b+2,2*b+2)+((2*b*b+b-2,) if four else ())

def odd(b,length,four=False):
    d=delays(b,four)
    f=bytearray(length)
    f[0]=1
    for i in range(1,length):
        f[i]=(sum(f[i-j] for j in d if i>=j)==1)
    return f

class Problem:
    def __init__(self):
        self.n=0
        self.cl=[]
    def var(self):
        self.n+=1
        return self.n
    def clause(self,*l):
        self.cl.append(l)
    def rule(self,out,l):
        self.clause(-out,*l)
        for x,y in itertools.combinations(l,2):
            self.clause(-out,-x,-y)
        for x in l:
            self.clause(out,-x,*(y for y in l if y!=x))
    def atmostone(self,l):
        prev=None
        for x in l:
            q=self.var()
            self.clause(-x,q)
            if prev:
                self.clause(-prev,q)
                self.clause(-prev,-x)
            prev=q
    def solve(self,timeout=2,solver='kissat'):
        cnf=('p cnf %d %d\n'%(self.n,len(self.cl))+''.join(' '.join(map(str,l))+' 0\n' for l in self.cl)).encode()
        try:
            r=subprocess.run([solver,'-q'],input=cnf,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=timeout)
        except subprocess.TimeoutExpired:
            return 'timeout'
        if r.returncode==20: return 'unsat'
        if r.returncode!=10: raise ValueError((r.returncode,r.stderr[:500],r.stdout[:500]))
        m={int(x) for s in r.stdout.splitlines() if s.startswith(b'v ') for x in s[2:].split()}
        assert all(any(x in m for x in l) for l in self.cl)
        return m

def overlap(b,L,four=False,limit=1,ext=0,extra=()):
    d=delays(b,four)
    p=Problem()
    g=[p.var() for i in range(L+ext)]
    for i in range(len(g)-d[-1]):
        p.rule(g[i],[g[i+j] for j in d])
    p.clause(*g[:d[-1]])
    f=odd(b,L,four)
    if limit: p.atmostone([g[i] for i in range(L) if f[i]])
    else:
        for i in range(L):
            if f[i]: p.clause(-g[i])
    for l in extra:
        p.clause(*l)
    return p,g,f

def probe(b,L,four=False,limit=1,ext=0,extra=(),timeout=2,solver='kissat',show=0):
    p,g,f=overlap(b,L,four,limit,ext,extra)
    start=time.monotonic()
    m=p.solve(timeout,solver)
    dt=time.monotonic()-start
    if isinstance(m,str):
        print(b,L,limit,m,round(dt,3),flush=True)
        return m
    print(b,L,limit,'sat',round(dt,3),[i for i in range(L) if f[i] and g[i] in m],sum(x in m for x in g),flush=True)
    if show:
        for z in range(min(show,L//b)):
            print('%3d'%z,''.join('.abX'[f[i]+2*(g[i] in m)] for i in range(b*z,min(b*z+2*b,L),2)))
    return [int(x in m) for x in g]
