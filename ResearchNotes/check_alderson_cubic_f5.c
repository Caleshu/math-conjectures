#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#define F 78125
#define W 300
static unsigned char der[F][W], image[625][6], ucoord[25],vcoord[25];
static uint64_t count[3], reps[3];
static int m(int x){return (x+1000)%5;}
static int test(int f,int g){
 uint32_t a[6]={0};for(int d=0;d<6;d++)for(int j=50*d;j<50*(d+1);j++)a[d]|=UINT32_C(1)<<(der[f][j]+5*der[g][j]);
 for(int x=0;x<25;x++)if(a[0]>>x&1)for(int y=0;y<25;y++)if(a[5]>>y&1){
  int k=x*25+y,d=1;
  for(;d<=4;d++)if(!(a[d]>>image[k][d]&1))break;if(d==5)return 1;
 }
 return 0;
}
static int reduced(int f,int g){
 int x[4],y[4],i=0,j=0;
 for(int k=0;k<4;k++){x[k]=f%5;y[k]=g%5;f/=5;g/=5;}
 while(i<4&&!x[i])i++;
 while(j<4&&!y[j])j++;
 if(i==4)return j==4?0:-1;
 if(x[i]!=1)return -1;
 if(j==4)return 1;
 return i<j&&y[j]==1&&x[j]==0?2:-1;
}
int main(void){
 int dir[6][2]={{1,0},{1,1},{1,2},{1,3},{1,4},{0,1}},mons[25][7];
 for(int x=0;x<25;x++){ucoord[x]=x%5;vcoord[x]=x/5;int a=x%5,b=x/5;
  mons[x][0]=m(a*a*a);mons[x][1]=m(a*a*b);mons[x][2]=m(a*b*b);mons[x][3]=m(b*b*b);mons[x][4]=m(a*a);mons[x][5]=m(a*b);mons[x][6]=m(b*b);}
 for(int a=0;a<25;a++)for(int b=0;b<25;b++)for(int d=0;d<6;d++){int x=dir[d][0],y=dir[d][1];image[25*a+b][d]=m(x*ucoord[a]+y*ucoord[b])+5*m(x*vcoord[a]+y*vcoord[b]);}
 for(int f=0;f<F;f++){
  int z=f,c[7],val[25];for(int j=0;j<7;j++){c[j]=z%5;z/=5;}for(int i=0;i<25;i++){z=0;for(int j=0;j<7;j++)z+=c[j]*mons[i][j];val[i]=m(z);}
  for(int d=0;d<6;d++)for(int t=1;t<=2;t++)for(int i=0;i<25;i++){
   int j=m(ucoord[i]+t*dir[d][0])+5*m(vcoord[i]+t*dir[d][1]);
   der[f][50*d+25*(t-1)+i]=m((t==1?1:3)*(val[j]-val[i]));
  }
 }
 for(int a=0;a<625;a++)for(int b=0;b<625;b++){
  int rank=reduced(a,b);if(rank<0)continue;reps[rank]++;
  for(int x=0;x<125;x++)for(int y=0;y<125;y++){
   int f=a+625*x,g=b+625*y;
   if(!test(f,g)){printf("Counterexample: %d %d, rank %d\n",f,g,rank);return 1;}
   count[rank]++;
  }
 }
 for(int k=0;k<3;k++)printf("rank %d: %llu reduced cubic parts and %llu checks\n",k,(unsigned long long)reps[k],(unsigned long long)count[k]);
 return reps[0]!=1||reps[1]!=156||reps[2]!=806;
}