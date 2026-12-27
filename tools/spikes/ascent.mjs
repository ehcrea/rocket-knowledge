// Spike: 2-stage kerolox launcher, 2D ascent over a round, turning Earth. Fixed step, simple guidance.
const MU=3.986004e14,RE=6371000,G0=9.80665,OM=7.2921e-5;
const R={A:15.2,s:[{dry:22000,prop:400000,T0:7.6e6,Tv:8.2e6,Isp0:282,Ispv:311},{dry:4500,prop:108000,T0:0,Tv:9.3e5,Isp0:0,Ispv:348}],fair:1800,pay:8000};
function atm(h){ // ISA to 86 km in the usual layers, exponential above
 const L=[[0,288.15,-.0065,101325],[11000,216.65,0,22632],[20000,216.65,.001,5474.9],[32000,228.65,.0028,868.02],[47000,270.65,0,110.91],[51000,270.65,-.0028,66.94],[71000,214.65,-.002,3.956]];
 if(h>84852)return{p:.37*Math.exp(-(h-84852)/6000),T:187};let b=L[0];for(const l of L)if(h>=l[0])b=l;const T=b[1]+b[2]*(h-b[0]);
 return{p:b[2]?b[3]*Math.pow(T/b[1],-G0*.0289644/(8.31446*b[2])):b[3]*Math.exp(-G0*.0289644*(h-b[0])/(8.31446*b[1])),T}}
const cd=M=>M<.8?.3:M<1.2?.3+.5*(M-.8):Math.max(.25,.5-.08*(M-1.2));
function fly(kick,dt=1/20,HT=200000,log){let x=0,y=RE,vx=OM*RE*Math.cos(28.5*Math.PI/180),vy=0,k=0,p=R.s.map(s=>s.prop),t=0,fair=1,loss={g:0,d:0,s:0},ev=[],mq=[0,0,0],mg=0,co=0,dv=0;
 while(t<900){const r=Math.hypot(x,y),h=r-RE,ux=x/r,uy=y/r,ex=uy,ey=-ux;const rx=vx-OM*Math.cos(28.5*Math.PI/180)*r*ex,ry=vy-OM*Math.cos(28.5*Math.PI/180)*r*ey,V=Math.hypot(rx,ry),{p:pr,T}=atm(Math.max(0,h)),rho=pr/(287.05*T),q=.5*rho*V*V;
 const vr=vx*ux+vy*uy,vh=vx*ex+vy*ey;if(q>mq[0])mq=[q,t,h,V];
 const m=(k?0:R.s[0].dry+p[0])+R.s[1].dry+p[1]+R.pay+(fair?R.fair:0);
 let s=R.s[k],Th=0,md=0;const on=p[k]>0&&t>=co;
 let g=MU/r/r;
 if(on){Th=k?s.Tv:s.Tv-(s.Tv-s.T0)*pr/101325;md=(k?s.Tv:s.T0)/((k?s.Ispv:s.Isp0)*G0);let th=1;if(!k&&q>30000)th=.75;if(Th*th/m>4.5*G0)th=4.5*G0*m/Th;Th*=th;md*=th}
 let dx,dy;// thrust direction
 if(!k){if(V<60||t<12){dx=ux;dy=uy}else if(t<12+12){const a=kick*Math.min(1,(t-12)/4);dx=ux*Math.cos(a)+ex*Math.sin(a);dy=uy*Math.cos(a)+ey*Math.sin(a)}else{dx=rx/V;dy=ry/V}}
 else{const vc=Math.sqrt(MU/r);const tgo=Math.max(5,(R.s[1].Ispv*G0)*(m/Th||1)*(1-Math.exp(-(vc-vh)/(R.s[1].Ispv*G0))));const need=6*(HT-h)/tgo/tgo-4*vr/tgo+g-vh*vh/r;const sa=Math.max(-.5,Math.min(.95,need/(Th/m||1)));dx=ux*sa+ex*Math.sqrt(1-sa*sa);dy=uy*sa+ey*Math.sqrt(1-sa*sa)}
 const D=q*cd(V/Math.sqrt(1.4*287.05*T))*R.A;const ax=Th/m*dx-g*ux-(V?D/m*rx/V:0),ay=Th/m*dy-g*uy-(V?D/m*ry/V:0);
 const vi=Math.hypot(vx,vy);if(on){loss.g+=g*(vr/vi)*dt;loss.d+=D/m*dt;dv+=Th/m*dt;loss.s+=Th/m*(1-(dx*vx+dy*vy)/vi)*dt;mg=Math.max(mg,Th/m/G0)}
 vx+=ax*dt;vy+=ay*dt;x+=vx*dt;y+=vy*dt;p[k]-=md*dt;t+=dt;
 if(!k&&p[0]<=0){ev.push(['MECO/sep',t,h,V]);k=1;co=t+6}
 if(fair&&k&&h>110000){fair=0;ev.push(['fairing',t,h,V])}
 if(h<-10)return{fail:'ground',t,ev};
 if(k&&vh>=Math.sqrt(MU/r)&&t>co){const e=(vx*vx+vy*vy)/2-MU/r,H=x*vy-y*vx,a=-MU/2/e,ec=Math.sqrt(Math.max(0,1+2*e*H*H/MU/MU));return{t,h,peri:a*(1-ec)-RE,apo:a*(1+ec)-RE,left:p[1],dv,loss,mq,mg,ev,twr:(R.s[0].T0)/((R.s[0].dry+R.s[0].prop+R.s[1].dry+R.s[1].prop+R.pay+R.fair)*G0)}}
 if(p[1]<=0)return{fail:'dry',t,h,v:Math.hypot(vx,vy),ev}}return{fail:'time',ev}}
let best=null;for(let d=1;d<=14;d+=.5){const r=fly(d*Math.PI/180);const ok=!r.fail&&r.peri>150000;console.log(d,r.fail||'orbit',r.peri?`${(r.peri/1e3).toFixed(0)}x${(r.apo/1e3).toFixed(0)} km left ${(r.left/1e3).toFixed(1)} t`:'');if(ok&&(!best||r.left>best.r.left))best={d,r}}
console.log(JSON.stringify(best,(k,v)=>typeof v=='number'?+v.toFixed(2):v,1));
const s=R.s,mp=R.pay+R.fair,m1=s[0].dry+s[0].prop+s[1].dry+s[1].prop+mp;console.log('ideal dv',311*G0*Math.log(m1/(m1-s[0].prop)),348*G0*Math.log((s[1].dry+s[1].prop+R.pay)/(s[1].dry+R.pay)));
if(best)for(const f of[30,60,120]){const r=fly(best.d*Math.PI/180,1/f);console.log('step 1/'+f,(r.peri/1e3).toFixed(1),(r.apo/1e3).toFixed(1))}
let c=performance.now();fly(best?best.d*Math.PI/180:.05,1/120);console.log('whole ascent at 1/120 s:',(performance.now()-c).toFixed(1),'ms');
// orbit examples
const P=a=>2*Math.PI*Math.sqrt(a**3/MU);for(const h of[200,400,35786])console.log(h,'km v',Math.sqrt(MU/(RE+h*1e3)).toFixed(0),'T min',(P(RE+h*1e3)/60).toFixed(1));
const hoh=(a,b)=>{const r1=RE+a,r2=RE+b;return[Math.sqrt(MU/r1)*(Math.sqrt(2*r2/(r1+r2))-1),Math.sqrt(MU/r2)*(1-Math.sqrt(2*r1/(r1+r2)))]};console.log('hohmann 200-400',hoh(2e5,4e5),'200-GEO',hoh(2e5,35786e3));
