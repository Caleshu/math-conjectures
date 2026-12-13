#!/usr/bin/env node
"use strict";
// An independent subset certificate. Run with node check_splits.js [10 49] [--one] [--rows].
// All polynomial coefficients use native BigInt. No external packages.
const check = (ok, msg) => { if (!ok) throw Error(String(msg)); };

// Multiply by (1-q^a)/(1-q^b). Check every coefficient of the remainder.
function ratio(p, a, b) {
    const length = p.length + a - b;
    check(length > 0, "empty ratio");
    const y = new Array(length);
    for (let i = 0; i < length; ++i)
        y[i] = (p[i] ?? 0n) - (p[i-a] ?? 0n) + (y[i-b] ?? 0n);
    for (let i = length; i < length + b; ++i)
        check((p[i] ?? 0n) - (p[i-a] ?? 0n) + (y[i-b] ?? 0n) === 0n,
              "non-polynomial ratio");
    return y;
}

function diff(p) {
    const y = new Array(p.length+1);
    for (let j = 0; j <= p.length; ++j)
        y[j] = (p[j] ?? 0n) - (p[j-1] ?? 0n);
    return y;
}

// Sliding minimum/maximum at spacing 3. A single zero at j=s-3 represents
// the zero tail to the left until that tail is entirely outside the window.
function windowBound(p, m, upper) {
    const y = new Array(p.length+3*m);
    for (let s = 0; s < 3; ++s) {
        const index = [s-3], val = [0n];
        let start = 0;
        for (let j=s; j < y.length; j+=3) {
            const a = p[j] ?? 0n;
            while (start < index.length && index[start] < j-3*m) ++start;
            while (val.length > start &&
                   (upper ? val[val.length-1] <= a : val[val.length-1] >= a)) {
                index.pop();
                val.pop();
            }
            index.push(j);
            val.push(a);
            y[j] = val[start];
        }
    }
    return y;
}

function checkWindows() {
    // Straight zero-extended scan on signed data, including windows longer
    // than the entire polynomial, and two boundary cases of length 1.
    for (const p of [[1n], [-3n], [-3n, 5n, 1n, -7n, 0n, 2n, 4n]]) {
        for (let m=0; m<=49; ++m) for (const upper of [false, true]) {
            const f = windowBound(p, m, upper);
            for (let j=0; j<f.length; ++j) {
                let x = p[j] ?? 0n;
                for (let h=1; h<=m; ++h) {
                    const y = p[j-3*h] ?? 0n;
                    if (upper ? x < y : x > y) x = y;
                }
                check(f[j] === x, "bad window");
            }
        }
    }
}

// p times a Gaussian binomial [n choose k]_(q^2) by successive smaller
// Gaussian binomials [n choose j]_(q^2).  No numeric evaluation at q.
function gauss(p, n, k) {
    for (let j=1; j<=Math.min(k,n-k); ++j) p = ratio(p, 2*(n+1-j), 2*j);
    return p;
}

// One common denominator D* for all (t,u) at this n.
// C / D* = [n]!_z / ( (1+z)^a (1+z+z^2)^b (1+z^2)^c ).
function bounds(n, a, b, c) {
    let p = [1n];
    for (let i=1; i<=n; ++i) p = ratio(p, 2*i, 2);
    for (let i=0; i<a; ++i) p = ratio(p, 2, 4);
    for (let i=0; i<b; ++i) p = ratio(p, 2, 6);
    for (let i=0; i<c; ++i) p = ratio(p, 4, 8);
    check(p.every(v=>v>=0n), "unexpected negative in C/D*");
    for (let i=1; i<=n; ++i) p = ratio(p, 2*i-1, 1); // O_n
    const N = 2*n*n+n+3-2*a-4*b-4*c;
    const result = Array.from({length:3},()=>new Array(N).fill(0n));
    for (let k=0; k<=n; ++k) {
        const m = n-k, d = diff(p);
        const parts = [windowBound(d,m,false), windowBound(d,m,true),
                       windowBound(diff(d),m,true)];
        for (let h=0; h<3; ++h) {
            const g = gauss(parts[h], n, k);
            check(k + g.length <= N, "support overrun");
            const dest = result[h];
            for (let j=0; j<g.length; ++j) dest[k+j] += g[j];
        }
        if (m) p = ratio(p, 2*k+2, 2*m-1);
    }
    return result;
}

// Only multiplications from here on. Multiply by 1+q^step, or by
// 1+s*q^2+q^4 with s=1 or 4.  These are the aggregate weights.
function pair(p,step) {
    const v = new Array(p.length+step);
    for (let j=0; j<v.length; ++j) v[j]=(p[j]??0n)+(p[j-step]??0n);
    return v;
}

function three(p,s) {
    const v = new Array(p.length+4);
    for (let j=0; j<v.length; ++j) v[j]=(p[j]??0n)+s*(p[j-2]??0n)+(p[j-4]??0n);
    return v;
}

function test(n,t,u,[l,h,v]) {
    const N = 2*n*n+n+3-4*(t+u);
    check(l.length===N && h.length===N && v.length===N, "unexpected length");
    let A=0, Z=N-1, ties=0;
    while (A < N && l[A]>=0n) ++A;
    while (Z>=0 && h[Z]<=0n) --Z;
    for (let j=A+1; j<=Z; ++j) {
        if (v[j]>0n) throw Error("positive curvature bound "+[n,t,u,A,Z,j].join(","));
        if (v[j]===0n) ++ties;
    }
    return [A,Z,ties];
}

function run(n,one,rows) {
    const a=Math.floor(n/2), b=Math.floor(n/3), c=Math.floor(n/4);
    let core = bounds(n,a,b,c);
    for (let j=0; j<a; ++j) core=core.map(f=>pair(f,2));
    let count=0, total=0, zeros=0, largest=0;
    for (let u=1; u<=(one ? 1 : c); ++u) {
        let r=core;
        const lastT=one ? 0 : Math.floor((n-4*u)/3);
        for (let j=0; j<c-u; ++j) r=r.map(f=>pair(f,4));
        for (let j=0; j<u; ++j) r=r.map(f=>three(f,4n));
        check(b-u-lastT>=0, "R exponent");
        for (let j=0; j<b-u-lastT; ++j) r=r.map(f=>three(f,1n));
        for (let t=lastT; t>=0; --t) {
            const [A,Z,ties] = test(n,t,u,r);
            const width = Math.max(0,Z-A);
            if (rows) console.log("row",n,t,u,A,Z,ties);
            ++count;
            total+=width;
            zeros+=ties;
            largest=Math.max(largest,width);
            if (t) r=r.map(f=>three(f,1n));
        }
    }
    console.log(n,count,largest,total,zeros);
    return [count,total,zeros];
}

const args=process.argv.slice(2);
const first=Number(args[0]??10), last=Number(args[1]??49);
const one=args.includes("--one"), rows=args.includes("--rows");
check(Number.isInteger(first) && Number.isInteger(last) && first>=10 && first<=last && last<=49,
      "usage: node check_splits.js 10 49 [--one] [--rows]");
checkWindows();
console.log("n triples max_width V_entries V_zeros");
if (rows) console.log("# row n t u A Z zeros");
let totals=[0,0,0];
for (let n=first; n<=last; ++n) {
    const x=run(n,one,rows);
    totals=totals.map((z,j)=>z+x[j]);
}
if (first===10 && last===49) check(totals[0]===(one ? 40 : 1669),"missing triple");
console.log("PASS: triples=%d V_entries=%d V_zeros=%d",...totals);
