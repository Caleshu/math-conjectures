#pragma once
#include "regular.hpp"
// A partition is refined by sorting neighbors' color multisets.
// At a nondiscrete fixed point individualize in the smallest nonsingleton cell.
// Count the leaves giving the same lexicographically least entire matrix.
using Matrix=array<M,17>;
struct Partition{
    M cell[17]{};
    int n=0;
    void put(M x){if(x)cell[n++]=x;}
};
struct Canon{
    const G& g;
    int h;
    U nperm=0;
    Matrix best{};
    void visit(Partition p,U copies){
        while(p.n<h){
            Partition q;
            M keys[17]{};
            for(int i=0;i<p.n;i++)for(int x:Bits{p.cell[i]})
                for(int y:Bits{g[x]})keys[y]=32*keys[y]+(i+1);
            for(int i=0;i<p.n;i++)for(M s=p.cell[i];s;){
                M val=~M(0),part=0;
                for(int x:Bits{s}){
                    if(keys[x]<val){val=keys[x];part=0;}
                    if(keys[x]==val)part|=bit(x);
                }
                q.put(part);s^=part;
            }
            if(q.n==p.n)break;
            p=q;
        }
        if(p.n==h){
            Matrix code{};
            int image[17];
            for(int i=0;i<h;i++)image[fst(p.cell[i])]=i;
            for(int i=0;i<h;i++)for(int y:Bits{g[fst(p.cell[i])]})code[i]|=bit(image[y]);
            if(!nperm||code<best){best=code;nperm=copies;}
            else if(code==best)nperm+=copies;
            return;
        }
        int j=-1;
        for(int i=0;i<p.n;i++)if(sz(p.cell[i])>1&&(j<0||sz(p.cell[i])<sz(p.cell[j])))j=i;
        ensure(j>=0);
        M remaining=p.cell[j];
        while(remaining){
            int x=get(remaining);
            U identical=1;
            for(int y:Bits{remaining})if(!((g[x]^g[y])&~(bit(x)|bit(y)))){
                identical++;remaining^=bit(y);
            }
            Partition q;
            for(int k=0;k<p.n;k++)if(k==j){
                q.put(bit(x));q.put(p.cell[k]^bit(x));
            }else q.put(p.cell[k]);
            visit(q,copies*identical);
        }
    }
    void compute(){
        Partition p;p.put(low(h));visit(p,1);
    }
};

