#!/usr/bin/env python3
"""Private, one-process-at-a-time connected order-11 verification.
Requires nauty geng and batch11 compiled from the adjacent C++ source.
RECORDS are stored per residue. A completed residue is skipped only when
generation, verification, and the graph counts all succeeded.
"""
import os,re,subprocess,pathlib,sys,time
from pathlib import Path
MOD=256
def result(i):
    where=Path("order11")/f"part{i:03d}.log"
    info=Path("order11")/f"part{i:03d}.gen"
    if not where.exists() or not info.exists():return None
    log=where.read_text()
    if "CANDIDATE" in log:raise ValueError(f"Inspect candidate in {where}")
    a=re.search(r"^FINISHED checked=(\d+) .*?routes=([\d,]+).*?cpu=([\d.]+) wall=([\d.]+)",log,re.M)
    b=re.search(r"^>Z (\d+) graphs generated",info.read_text(),re.M)
    if a is None or b is None:return None
    assert a[1]==b[1]
    c=list(map(int,a[2].split(',')))
    assert c[3]==0 and sum(c)==int(a[1])
    return int(a[1]),c,float(a[3]),float(a[4])
def run():
    Path("order11").mkdir(exist_ok=True)
    start=time.monotonic()
    for i in range(MOD):
        if result(i) is not None:continue
        if time.monotonic()-start>19*3600:
            print("Time budget pause before part",i,flush=True)
            return
        where=Path("order11")/f"part{i:03d}.log"
        info=Path("order11")/f"part{i:03d}.gen"
        # Never overwrite a partial log. On a genuine interruption preserve
        # it before rechecking its residue from the start.
        if where.exists() or info.exists():
            raise ValueError(f"Unfinished log for {i}. Check its process before retrying.")
        fast=not Path("order10-prefix.log").exists() or "FINISHED" in Path("order10-prefix.log").read_text()
        ratio=".17" if fast else ".085"
        with info.open("x") as gen, where.open("x") as out:
            p=subprocess.Popen(["geng","-c","11",f"{i}/{MOD}"],stdout=subprocess.PIPE,stderr=gen)
            try:
                v=subprocess.run(["./batch11","0",ratio,"1","200000"],stdin=p.stdout,stdout=out)
            finally:
                p.stdout.close();p.wait()
        if p.returncode or v.returncode or result(i) is None:raise RuntimeError(f"failed in {i}")
        print("passed residue",i,"count",result(i)[0],flush=True)
    summary()
def summary():
    vals=[];missing=[]
    for i in range(MOD):
        r=result(i)
        if r is None:missing.append(i)
        else:vals.append(r)
    count=sum(x[0] for x in vals);cpu=sum(x[2] for x in vals);wall=sum(x[3] for x in vals)
    print("completed",len(vals),"total",count,"routes",[sum(x[1][j] for x in vals) for j in range(5)],"cpu",round(cpu,2),"wall",round(wall,2),"remaining",len(missing),"next",missing[:4])
    if not missing:assert count==1006700565
if __name__=="__main__":
    if "run" in sys.argv:run()
    else:summary()
