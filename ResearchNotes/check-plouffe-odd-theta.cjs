function exactThetaProductAtI(p, digits) {
  const scale = 10n ** BigInt(digits);
  const multiply = ([a, b], [c, d]) => [(a*c-b*d)/scale, (a*d+b*c)/scale];
  const one = [scale, 0n];
  function atanInverse(n) {
    let sum=0n, power=n;
    for (let k=0n; ; k++, power*=n*n) {
      const term = scale / ((2n*k+1n)*power);
      if (term===0n) return sum;
      sum += (k%2n===0n ? term : -term);
    }
  }
  const pi = 16n*atanInverse(5n)-4n*atanInverse(239n);
  function expSeries(x, imaginary) {
    let a=scale, b=0n, t=scale;
    for (let k=1n; ; k++) {
      t=t*x/(scale*k);
      if (t===0n) return [a,b];
      const r = imaginary ? Number(k%4n) : 0;
      if (r===0) a+=t;
      if (r===1) b+=t;
      if (r===2) a-=t;
      if (r===3) b-=t;
    }
  }
  function power(z, n) {
    let r=one;
    for (; n>0; n=Math.floor(n/2), z=multiply(z,z)) if (n%2===1) r=multiply(r,z);
    return r;
  }
  const n=p*p;
  const base = expSeries(-pi/BigInt(n),false);
  function theta(q) {
    let a=scale, b=0n, term=q, q2=multiply(q,q), step=multiply(q,q2);
    for (let k=1; k<=700; k++) {
      a+=2n*term[0];
      b+=2n*term[1];
      if(term[0]===0n && term[1]===0n) break;
      term=multiply(term,step);
      step=multiply(step,q2);
    }
    return [a,b];
  }
  const den = power(theta(power(base,n)),4)[0];
  let poly=[scale];
  function addFactor(g) {
    const out=Array(poly.length+g.length-1).fill(0n);
    for(let i=0;i<poly.length;i++) for(let j=0;j<g.length;j++) out[i+j]+=poly[i]*g[j];
    poly=out.map(c=>c/scale);
  }
  function root(q,u) {
    const z=power(theta(q),4), u2=BigInt(u)**2n;
    return z.map(c=>c*u2*scale/den);
  }
  for(const u of Array.from({length:n},(_,i)=>i+1).filter(i=>n%i===0)) {
    const w=n/u;
    const m=power(base,u*u);
    const phase=w===1 ? one : expSeries(2n*pi/BigInt(w),true);
    let q=m;
    for(let v=0;v<=Math.floor(w/2);v++, q=multiply(q,phase)) {
      let aG=u,bG=w;
      while(bG) [aG,bG]=[bG,aG%bG];
      let g=aG,h=v;
      while(h) [g,h]=[h,g%h];
      if(g!==1) continue;
      const [a,b]=root(q,u);
      if(v===0) addFactor([-a,scale]);
      else addFactor([(a*a+b*b)/scale,-2n*a,scale]);
    }
  }
  let maxResidual=0n;
  const coefficients=poly.map(x=>{
    const c=(x+(x<0n?-scale:scale)/2n)/scale;
    const z=x-c*scale;
    if (z>maxResidual) maxResidual=z;
    if (-z>maxResidual) maxResidual=-z;
    return c.toString();
  });
  if (maxResidual*4n>=scale) throw Error("Coefficient enclosure has not separated the integers");
  const scaledArgument = BigInt(p)*scale*theta(power(base,n*n))[0]/theta(power(base,n))[0];
  return {coefficients, scaledArgument, residualDigits:digits-maxResidual.toString().length};
}


function div(a,b) {
  let r=a.slice(),d=a.length-b.length,q=Array(Math.max(0,d+1)).fill(0n);
  for(let k=d;k>=0;k--){const c=r[k+b.length-1];q[k]=c;if(c)for(let j=0;j<b.length;j++)r[k+j]-=c*b[j];}
  return [q,r.slice(0,b.length-1)];
}

function testModP(coeff,p) {
  const mod=n=>((n%p)+p)%p;
  const f=coeff.map(v=>mod(Number(v%BigInt(p))));
  const d=f.length-1;
  function mult(a,b) {
    const c=new Float64Array(2*d-1);
    for(let i=0;i<d;i++)if(a[i])for(let j=0;j<d;j++)c[i+j]+=a[i]*b[j];
    for(let i=2*d-2;i>=d;i--) {
      const r=mod(c[i]);
      if(r)for(let j=0;j<d;j++)c[i-d+j]-=r*f[j];
    }
    return c.slice(0,d).map(mod);
  }
  function power(v,e) {
    let a=new Float64Array(d);
    a[0]=1;
    for(;e;e=Math.floor(e/2),v=mult(v,v))if(e%2)a=mult(a,v);
    return a;
  }
  function degree(a) {for(let i=a.length-1;i>=0;i--) if(a[i])return i;return -1;}
  function gcd(a,b) {
    while(degree(b)>=0) {
      const m=degree(b);
      let inv=1;
      while(inv*b[m]%p!==1)inv++;
      for(let i=degree(a);i>=m;i--) {
        const factor=mod(a[i]*inv);
        for(let j=0;j<=m;j++)a[i-m+j]=mod(a[i-m+j]-factor*b[j]);
      }
      [a,b]=[b,a];
    }
    return degree(a);
  }
  const checks=new Set([1,d]);
  for(let k=2;k<=d;k++)if(d%k===0&&!Array.from({length:Math.floor(Math.sqrt(k))-1},(_,i)=>i+2).some(j=>k%j===0))checks.add(d/k);
  let h=new Float64Array(d);
  h[1]=1;
  for(let k=1;k<=d;k++){
    h=power(h,p);
    if(checks.has(k)){
      const r=Array.from(h);
      r[1]=mod(r[1]-1);
      if(k===d)return {prime:p,step:k,passed:degree(r)<0};
      if(gcd(f.slice(),r)>0)return {prime:p,step:k,passed:false};
    }
  }
}

function monicSquareRoot(F) {
 const d=(F.length-1)/2;
 if(!Number.isInteger(d))return null;
 let q=Array(d+1).fill(0n);
 q[d]=1n;
 for(let j=d-1;j>=0;j--){let k=d+j,s=0n;for(let i=j+1;i<d;i++)s+=q[i]*q[k-i];let t=F[k]-s;if(t%2n!==0n)return null;q[j]=t/2n}
 let c=Array(F.length).fill(0n);
 for(let i=0;i<=d;i++)for(let j=0;j<=d;j++)c[i+j]+=q[i]*q[j];
 return c.every((x,i)=>x===F[i])?q:null;
}

function checkGaussianOrbits(limit) {
  function bezout(a,b) {
    let [r,s]=[a,b], [u,v]=[1,0];
    while(s) {const q=Math.floor(r/s);[r,s]=[s,r-q*s];[u,v]=[v,u-q*v];}
    return [r,u];
  }
  function canonicalQuarterTurn([u,v,w]) {
    const [a,coef]=bezout(2*v,w);
    const b=u*w/a;
    const c=((( -coef*u*(b+1)/2 )%b)+b)%b;
    return [a,c,b];
  }
  function contains([u,v,w],x,y) {return x%u===0 && (y-2*v*(x/u))%w===0;}
  let classes=0,fixedTotal=0;
  for(let n=3;n<=limit;n+=2) {
    let reps=[];
    for(let u=1;u<=n;u++)if(n%u===0) {
      const w=n/u,g=bezout(u,w)[0];
      for(let v=0;v<w;v++)if(bezout(g,v)[0]===1)reps.push([u,v,w]);
    }
    const lookup=new Set(reps.map(a=>a.join(",")));
    let fixed=[];
    for(const a of reps) {
      const turn=canonicalQuarterTurn(a);
      if (!contains(turn,2*a[1],-a[0]) || !contains(turn,a[2],0)) throw Error(`Incorrect rotated lattice at ${n}`);
      if(!lookup.has(turn.join(","))||canonicalQuarterTurn(turn).join(",")!==a.join(","))throw Error(`Bad involution at ${n}`);
      if(turn.join(",")===a.join(","))fixed.push(a);
    }
    const gaussian=[];
    for(let a=1;a*a<=n;a+=2)for(let b=-Math.floor(Math.sqrt(n));b<=Math.floor(Math.sqrt(n));b++) {
      if(b%2===0&&a*a+b*b===n&&bezout(a,Math.abs(b))[0]===1)gaussian.push([a,b]);
    }
    if(fixed.length!==gaussian.length)throw Error(`Wrong Gaussian count at ${n}`);
    for(const [a,b] of gaussian)if(fixed.filter(m=>contains(m,a,b)&&contains(m,-b,a)).length!==1)throw Error(`Wrong fixed lattice at ${n}`);
    classes+=reps.length;fixedTotal+=fixed.length;
  }
  return {limit,classes,fixedTotal};
}


const samples = [
  {
    "n": 9,
    "prime": 5,
    "normalizer": "3",
    "coefficients": [
      "-3",
      "-18",
      "27",
      "-24",
      "15",
      "-6",
      "1"
    ],
    "fixed": [
      "1"
    ]
  },
  {
    "n": 25,
    "prime": 13,
    "normalizer": "1",
    "coefficients": [
      "-1",
      "-2370",
      "2445",
      "-280",
      "-770",
      "524",
      "-110",
      "-40",
      "35",
      "-10",
      "1"
    ],
    "fixed": [
      "625",
      "14",
      "1"
    ]
  },
  {
    "n": 49,
    "prime": 5,
    "normalizer": "49",
    "coefficients": [
      "49",
      "-1028334580",
      "2828171514",
      "-46532802764",
      "162187302011",
      "-297998424696",
      "367326348900",
      "-339878741160",
      "249983157753",
      "-150912164508",
      "75914168358",
      "-32058095748",
      "11396605563",
      "-3438433488",
      "928919544",
      "-273126000",
      "112845579",
      "-58777068",
      "29823654",
      "-13288212",
      "5097225",
      "-1679160",
      "472164",
      "-111720",
      "21707",
      "-3332",
      "378",
      "-28",
      "1"
    ],
    "fixed": [
      "1"
    ]
  },
  {
    "n": 81,
    "prime": 5,
    "normalizer": "59049",
    "coefficients": [
      "59049",
      "-276383298971736630",
      "31282480180567987551",
      "-1007114572244838754548",
      "-2185764707806841475621",
      "5918983462508795400114",
      "15579313551169102825821",
      "-120916896909450564221136",
      "330702080286209149577070",
      "-586358820927278218581444",
      "823889815225005907164546",
      "-1008710553202775100112104",
      "1101976940057145163922178",
      "-1068867602584888090280292",
      "918043919931950134185294",
      "-701445003017811327194256",
      "479831248335399716948499",
      "-295157074013057936864034",
      "163657665131002937629893",
      "-81977185942733493321804",
      "37224273195813372282369",
      "-15405356198615749952922",
      "5856117823419308090919",
      "-2068944820858216471968",
      "692678411336706881076",
      "-226797829756972984728",
      "75643111282575799404",
      "-26480556384849140400",
      "9679697591476164300",
      "-3564469410674344344",
      "1271230806089284884",
      "-427784046338134944",
      "134225199574501311",
      "-39235076202924954",
      "10797966953464185",
      "-2875862458624716",
      "777547787739309",
      "-224448518782242",
      "69964044542811",
      "-22617926795664",
      "7175417656446",
      "-2147256307044",
      "593130953970",
      "-149460161256",
      "34074067986",
      "-6972393924",
      "1268822718",
      "-203022288",
      "28149093",
      "-3316302",
      "322947",
      "-24948",
      "1431",
      "-54",
      "1"
    ],
    "fixed": [
      "1"
    ]
  },
  {
    "n": 121,
    "prime": 13,
    "normalizer": "1331",
    "coefficients": [
      "-1331",
      "-33822748643069576617878",
      "-73546264486592979059059851",
      "-46573060608562740283875543172",
      "184598585744673009909505730796",
      "-930252400861956980181142674708",
      "708300553052915999219046647028",
      "2239816634265035172445407261084",
      "-2110767061394159864298043838364",
      "-6884607290455853229880023124644",
      "18762012202575270424588006791852",
      "-23709589978755113629874539782756",
      "20245053305984429107780213629516",
      "-13747163101239215457257485772724",
      "8838784773307325189350147586964",
      "-6326188380320358469044680937668",
      "4958245273716093161663926050744",
      "-3706450689382254574142847515292",
      "2407115859316397699580679840480",
      "-1306431863961895494602492548692",
      "577891671083982286551600287196",
      "-199346023674904879061887886244",
      "47572459022400528996561509508",
      "-4570464926449575799631700660",
      "-816745649219812175925580508",
      "-1189055037597831865923796884",
      "2282562122193957775236468876",
      "-1996228777683534571363884148",
      "1270357561168694788862742780",
      "-664152561509382649788294276",
      "300574997351026238676759396",
      "-121135451223690622715123028",
      "44266363731042419102277834",
      "-14872546208655588292769160",
      "4655835033382825935890082",
      "-1379482587089026713921804",
      "394622486418719664963396",
      "-111550523453198724164028",
      "31803837092255715048540",
      "-9221741663736151186604",
      "2696032097224438030476",
      "-778836657763580690604",
      "217550003054439015268",
      "-57815238058279871532",
      "14504178143724651492",
      "-3441991727100661020",
      "783974997076763580",
      "-176447238607848780",
      "40757853535605712",
      "-9913939302030852",
      "2519102590266504",
      "-645118091940124",
      "160077800293620",
      "-37408037661324",
      "8092043534124",
      "-1603420361532",
      "288772483692",
      "-46911571740",
      "6812428260",
      "-874169340",
      "97619412",
      "-9294252",
      "733260",
      "-45980",
      "2145",
      "-66",
      "1"
    ],
    "fixed": [
      "1"
    ]
  }
];
for (const sample of samples) {
  const {n,prime,coefficients,fixed} = sample;
  const Q = coefficients.map(BigInt);
  const k = Math.sqrt(n);
  const D = 1000;
  const scale=10n**BigInt(D);
  const first = exactThetaProductAtI(k,D);
  const second = exactThetaProductAtI(k,D+100);
  if (first.coefficients.length !== second.coefficients.length || !first.coefficients.every((x,i)=>x===second.coefficients[i])) throw Error("Precision replay mismatch");
  const B=first.coefficients.map(BigInt);
  let H=Array.from({length:4*(B.length-1)+1},(_,i)=>i%4===0?B[i/4]:0n);
  for(let t=0;t<2;t++){
    const [next,residual]=div(H,Q);
    if(residual.some(x=>x!==0n))throw Error("Q does not divide twice");
    H=next;
  }
  if(H.length>397||H.some(x=>x<=-(10n**187n)||x>=10n**187n))throw Error("Unexpected quotient degree or height");
  if(first.scaledArgument<=0n||first.scaledArgument>=18n*scale)throw Error("Unexpected theta value");
  let h=0n;
  for(let j=H.length-1;j>=0;j--)h=h*first.scaledArgument/scale+scale*H[j];
  if(h<=scale)throw Error("Could not isolate the intended factor");
  if(!testModP(Q,prime).passed)throw Error("Finite field irreducibility failed");
  const [square,residual]=div(B,fixed.map(BigInt));
  if(residual.some(x=>x!==0n))throw Error("Wrong fixed factor");
  const root=monicSquareRoot(square);
  if(!root)throw Error("Residual modular product is not a square");
  console.log({n,minimalDegree:Q.length-1,prime,modularDegree:B.length-1,squareDegree:root.length-1});
}
console.log(checkGaussianOrbits(501));


if (process.argv.includes("--include-289")) {
  const B = exactThetaProductAtI(17,2100).coefficients.map(BigInt);
  const [square, residual] = div(B, [83521n,-322n,1n]);
  const C = monicSquareRoot(square);
  if (!C || C.length !== 153 || residual.some(x => x !== 0n)) {
    throw Error("Wrong square factor at 289");
  }
  console.log({n:289,modularDegree:B.length-1,squareDegree:C.length-1});
}
