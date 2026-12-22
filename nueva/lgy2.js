(()=>{const GP=(()=>{const nz=v=>{const l=Math.hypot(...v);return v.map(x=>x/l)};
const dirW=(t,dx,dy)=>{const x=-Math.sin(t),y=Math.cos(t);return x*dx+y*dy};
const d1=nz([0.6,-0.8]);
return {Ro:36.5,Ri:29,pin:1.8,backA:.9,
 aA:[27,-70],nM:[0.878,0.307,0.36],nE:[0.245,-0.921,0.3],nD:[0,-0.963,0.27],dO:[9,1,0],dR:13,off:{},
 wOut:(s)=>0.35+0.95*Math.max(0,dirW(s.t,d1[0],d1[1])),
 wIn:(s)=>3.6-3*Math.pow(Math.max(0,dirW(s.t,1,0.1)),2.2),
 wGC:(s,f)=>f?0.8+3.4*Math.pow(Math.max(0,s.z)/29,0.45):(s.z<-9?0.7:0)}})();

const Gyro=function(cv,opt){
 const C={x:44,y:45};let col=opt.color;
 const nrm=v=>{const l=Math.hypot(...v);return v.map(x=>x/l)},cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
 const rot=(v,k,t)=>{k=nrm(k);const c=Math.cos(t),s=Math.sin(t),kv=cr(k,v),d=dot(k,v);return [0,1,2].map(i=>v[i]*c+kv[i]*s+k[i]*d*(1-c))};
 const basis=n=>{n=nrm(n);let t=Math.abs(n[2])<.9?[0,0,1]:[1,0,0];const u=nrm(cr(n,t)),v=cr(n,u);return [u,v]};
 const P=opt.P;
 const nM=nrm(P.nM),nE=nrm(P.nE),nD=nrm(P.nD);
 const aA=nrm([P.aA[0],P.aA[1],0]),aB=nrm([-aA[1],aA[0],0]);
 const ctx=cv.getContext('2d');
 function draw(st){col=opt.color;
  const dpr=cv.width/88;ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,88,88);ctx.lineCap='round';ctx.strokeStyle=col;ctx.fillStyle=col;
  const T=v=>{let w=v;w=rot(w,nE,0);return w};
  const inner=v=>rot(rot(rot(v,aB,st.be),aA,st.al),[0,0,1],st.H);
  const outer=v=>rot(rot(v,aA,st.al),[0,0,1],st.H);
  const frm=v=>inner(rot(v,aA,st.de||0));
  const segs=[];
  function ring(n,r,xf,wf,kind){const [u,v]=basis(n);const N=140;let prev=null;for(let i=0;i<=N;i++){const t=i/N*2*Math.PI+(P.off[kind]||0);const p3=[0,1,2].map(j=>r*(u[j]*Math.cos(t)+v[j]*Math.sin(t)));const q=xf(p3);if(prev)segs.push({a:prev.q,b:q,t:(prev.t+t)/2,kind,wf});prev={q,t}}}
  // outer thin ring (face-on), inner outline (face-on), meridian, equator
  ring([0,0,1],P.Ro,outer,P.wOut,'out');
  ring([0,0,1],P.Ri,inner,P.wIn,'in');
  ring(nM,P.Ri,frm,P.wGC,'mer');
  ring(nE,P.Ri,frm,P.wGC,'eq');
  const back=[],front=[];for(const s of segs){const z=(s.a[2]+s.b[2])/2;(z<-0.3?back:front).push(Object.assign(s,{z}))}
  const line=(s,w,al)=>{ctx.globalAlpha=al;ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(C.x+s.a[0],C.y+s.a[1]);ctx.lineTo(C.x+s.b[0],C.y+s.b[1]);ctx.stroke()};
  for(const s of back){const w=s.wf(s,false);if(w>0)line(s,w,P.backA)}
  // rotor disk
  {const [u,v]=basis(nD);ctx.globalAlpha=1;ctx.beginPath();for(let i=0;i<=60;i++){const t=i/60*2*Math.PI;const p0=[0,1,2].map(j=>P.dR*(u[j]*Math.cos(t)+v[j]*Math.sin(t)));const pr=st.rm=='wob'?rot(p0,rot([1,0,0],nD,st.ga*0.5),0.13):p0;const p=[0,1,2].map(j=>P.dO[j]+pr[j]);const q=frm(p);i?ctx.lineTo(C.x+q[0],C.y+q[1]):ctx.moveTo(C.x+q[0],C.y+q[1])}ctx.fill();
  if(st.rm=='spoke'||st.rm=='shine'){ctx.save();ctx.clip();const DP=a=>{const p=[0,1,2].map(j=>P.dO[j]+P.dR*(u[j]*Math.cos(a)+v[j]*Math.sin(a)));const q=frm(p);return [C.x+q[0],C.y+q[1]]};
   const cq=frm(P.dO);const cx=C.x+cq[0],cy=C.y+cq[1];ctx.strokeStyle=opt.hi;ctx.fillStyle=opt.hi;
   if(st.rm=='spoke'){ctx.globalAlpha=.85;ctx.lineWidth=.9;for(const o of [0,Math.PI]){const a=DP(st.ga+o);ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(a[0],a[1]);ctx.stroke()}}
   else{for(let k=0;k<3;k++){const a0=st.ga+k*2.094;ctx.globalAlpha=.55;ctx.beginPath();ctx.moveTo(cx,cy);for(let i=0;i<=8;i++){const a=DP(a0+i*0.06);ctx.lineTo(a[0],a[1])}ctx.closePath();ctx.fill()}}
   ctx.restore();ctx.fillStyle=col;ctx.strokeStyle=col}}
  for(const s of front)line(s,s.wf(s,true),1);
  // pins
  ctx.globalAlpha=1;for(const [ax,xf] of [[aA,v=>rot(v,[0,0,1],st.H)],[aB,outer]])for(const sg of [1,-1]){const p=xf(ax.map(x=>x*P.Ro*sg));ctx.beginPath();ctx.arc(C.x+p[0],C.y+p[1],P.pin,0,7);ctx.fill()}
 }
 return {draw};
};


const a=document.querySelector('header a.brand'),cv=a&&a.querySelector('canvas.lgy');if(!cv)return;
const opt={color:'#353335',hi:'#F4F7FA',P:GP},G=Gyro(cv,opt),D=Math.PI/180,RM=matchMedia('(prefers-reduced-motion: reduce)');
const size=()=>{const w=cv.clientWidth,d=Math.max(2,devicePixelRatio||1),n=Math.round(w*d);if(n>8&&cv.width!==n){cv.width=cv.height=n}};
const theme=()=>{const dk=document.documentElement.getAttribute('data-theme')==='dark';opt.color=dk?'#ffffff':'#353335';opt.hi=dk?'#0B1620':'#F4F7FA'};
const S={ga:0,vs:0,al:0,va:0,be:0,vb:0,de:0,vd:0,H:0,vh:0};let last=scrollY,t0=performance.now();
const draw=()=>G.draw({ga:S.ga,al:S.al,be:S.be,de:S.de,H:S.H,rm:'shine'});
const cl=(x,m)=>Math.max(-m,Math.min(m,x));
const spr=(x,v,T,w,dt)=>{const ac=w*w*(T-x)-2*w*v;v+=ac*dt;return [x+v*dt,v]};
function frame(now){const y=scrollY,dy=y-last;last=y;const dt=Math.min(.05,Math.max(.001,(now-t0)/1000));t0=now;
 S.vs+=(dy/dt-S.vs)*Math.min(1,dt*5);
 S.ga+=dt*1000*D*(1+Math.min(1,Math.abs(S.vs)/1500));
 const f=cl(S.vs/1400,1),M=3;
 [S.al,S.va]=spr(S.al,S.va,f*M*D,6,dt);[S.H,S.vh]=spr(S.H,S.vh,f*M*0.6*D,5,dt);
 [S.be,S.vb]=spr(S.be,S.vb,f*M*3*D,5,dt);[S.de,S.vd]=spr(S.de,S.vd,f*M*6*D,3.6,dt);
 size();theme();draw();requestAnimationFrame(frame)}
size();theme();
const rs=()=>{size();if(RM.matches)draw()};addEventListener('resize',rs);document.addEventListener('visibilitychange',rs);addEventListener('pageshow',rs);a.querySelectorAll('img').forEach(i=>i.addEventListener('load',rs));if('ResizeObserver' in window)new ResizeObserver(rs).observe(a);
if(RM.matches){draw();new MutationObserver(()=>{theme();draw()}).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']})}else requestAnimationFrame(frame);
})()