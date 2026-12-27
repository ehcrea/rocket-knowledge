// Let's go to space!: the picture, the instruments and the controls round the flight in ascent.js. WebGL, no library.
// Two passes. First the Earth, its air, clouds and the stars, worked out for each pixel from the camera's height, so there is no ground to
// shake and no far end. Then the rocket and the pad with a depth range of their own, in metres from the camera. Places are double precision
// in here; the graphics chip only ever gets small numbers. Frames: world as in ascent.js with z south; L (east, up, south) under the camera.
const LAUNCH = (() => {
  const A = ASCENT, { RE, P0 } = PHYS, clamp = A.clamp, R = RE / 1000, TAU = 2 * Math.PI, ROUND = TAU * R;
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const norm = (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }, add = (a, b, k = 1) => [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k];
  const mod = (a, b) => a - b * Math.floor(a / b), mix = (a, b, t) => a + (b - a) * t;
  const TILES = [66000, 6600, 660, 66, 10].map((n) => ROUND / n);       // sizes of the pattern, km; each fits round the Earth a whole number of times
  const PIVOT = 25, MOUNT = 9;                                          // the rocket turns about 25 m above its nozzles, which stand 9 m above the ground
  const SUN = norm([0.62, 0.62, 0.48]);                                 // morning at the pad: the sun in the south-east

  // ---------------- the Earth: outlines drawn by hand for this site, about 2 to 5 degrees true. Longitude, latitude.
  const LAND = [
    [-168, 66, -156, 71, -128, 70, -110, 68, -95, 69, -82, 68, -82, 63, -94, 59, -88, 56, -80, 52, -78, 58, -77, 62, -70, 61, -64, 58, -56, 52, -66, 50, -65, 45, -70, 43, -74, 40, -76, 35, -81, 31, -80, 26, -82, 27, -84, 30, -90, 29.5, -97, 27, -97, 21, -94, 18, -90, 21, -87, 21, -88, 16, -83, 15, -83, 10, -78, 9, -80, 7.5, -86, 11, -95, 16, -105, 20, -112, 28, -114, 31, -110, 23, -115, 29, -118, 34, -124, 40, -124, 48, -132, 56, -145, 60, -158, 56, -165, 60],
    [-78, 8, -72, 12, -62, 10.5, -52, 5, -50, 0, -35, -6, -39, -17, -48, -26, -54, -34, -58, -38, -65, -42, -68, -50, -69, -55, -74, -52, -74, -42, -71, -30, -70, -18, -77, -12, -81, -5, -80, 1],
    [-6, 36, 10, 37, 11, 33, 20, 31, 32, 31, 35, 27, 39, 18, 43, 12, 51, 12, 48, 5, 40, -4, 41, -15, 35, -22, 32, -28, 26, -34, 18, -34, 12, -18, 13, -8, 9, 0, 9, 4, -5, 5, -13, 9, -17, 15, -16, 23, -10, 31],
    [-9, 37, -9, 43, -2, 44, -1, 47, 3, 51, 8, 54, 9, 57, 12, 54, 21, 55, 24, 59, 30, 60, 22, 61, 25, 65, 17, 61, 16, 56, 11, 59, 5, 60, 12, 66, 20, 70, 30, 70, 42, 67, 60, 69, 75, 72, 100, 77, 115, 73, 140, 72, 170, 69, 180, 68, 180, 65, 163, 60, 162, 53, 156, 58, 142, 59, 135, 54, 141, 51, 134, 43, 129, 41, 129, 35, 126, 35, 122, 40, 118, 38, 122, 36, 121, 30, 116, 23, 108, 21, 109, 12, 105, 9, 101, 13, 104, 1.5, 98, 9, 97, 17, 91, 22, 87, 21, 80, 14, 78, 8, 73, 17, 70, 22, 60, 25, 56, 27, 50, 30, 48, 29, 52, 24, 57, 24, 59, 22, 52, 16, 43, 13, 39, 21, 35, 28, 36, 36, 27, 37, 27, 41, 38, 41, 41, 42, 37, 46, 31, 46, 27, 42, 23, 40, 23, 37, 19, 42, 13, 45, 18, 40, 16, 38, 12, 42, 8, 44, 3, 42, 0, 39, -5, 36],
    [114, -22, 114, -34, 124, -33, 131, -31, 138, -35, 146, -39, 151, -34, 153, -26, 146, -19, 142, -11, 140, -17, 136, -12, 130, -12, 122, -18],
    [95, 5, 104, -2, 106, -6, 101, -2], [106, -6, 115, -8, 108, -8], [109, 1, 117, 7, 119, 5, 117, -3, 110, -3], [119, 0, 125, 1, 121, -5], [131, -1, 141, -3, 150, -10, 142, -9, 137, -7], [120, 18, 122, 18, 126, 7, 122, 7], [130, 32, 136, 34, 140, 36, 141, 41, 145, 44, 141, 45, 140, 40, 136, 36], [44, -25, 50, -15, 48, -25, 45, -26],
    [80, 9, 82, 7, 80, 6], [-5, 50, 1, 51, 0, 53, -3, 58, -6, 57], [-10, 52, -6, 52, -6, 55, -9, 54], [-24, 65, -14, 66, -18, 63], [173, -35, 178, -38, 174, -41, 168, -46, 172, -41], [-85, 22, -74, 20, -77, 20], [-74, 20, -68, 18.5, -73, 18], [-55, 60, -44, 60, -22, 70, -20, 80, -35, 83, -60, 80, -68, 76, -54, 70],
    [-180, -78, -150, -76, -100, -72, -60, -64, -60, -74, -20, -72, 30, -69, 80, -67, 140, -66, 180, -72, 180, -90, -180, -90]];
  const DRY = [[-16, 30, 10, 34, 32, 30, 36, 15, 20, 14, -16, 16], [36, 30, 48, 30, 58, 22, 50, 14, 44, 14], [54, 36, 70, 40, 108, 44, 100, 38, 75, 30, 60, 26], [116, -20, 142, -20, 142, -31, 118, -31], [-116, 38, -104, 38, -102, 26, -112, 28], [14, -18, 26, -20, 22, -30, 16, -30], [-71, -18, -67, -24, -69, -30, -72, -28]];
  function earthMap() {
    const W = 1024, H = 512, c = document.createElement('canvas'), g = c.getContext('2d'); c.width = W; c.height = H; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'lighter';
    const draw = (set, co) => { g.fillStyle = co; for (const p of set) { g.beginPath(); for (let i = 0; i < p.length; i += 2) g.lineTo((p[i] + 180) / 360 * W, (90 - p[i + 1]) / 180 * H); g.fill(); } };
    draw(LAND, '#f00'); draw(DRY, '#0f0');
    const d = g.getImageData(0, 0, W, H), s = d.data; // soften, so that the shader can roughen the coast
    for (let pass = 0; pass < 2; pass++) for (const ch of [0, 1]) for (const [n, m, sx, sy, r] of [[H, W, 1, W, ch ? 7 : 2], [W, H, W, 1, ch ? 7 : 2]]) for (let j = 0; j < n; j++) {
      const L = new Uint8Array(m); for (let i = 0; i < m; i++) L[i] = s[(j * sy + i * sx) * 4 + ch]; let sum = 0; for (let i = -r; i <= r; i++) sum += L[clamp(i, 0, m - 1)];
      for (let i = 0; i < m; i++) { s[(j * sy + i * sx) * 4 + ch] = sum / (2 * r + 1); sum += L[Math.min(m - 1, i + r + 1)] - L[Math.max(0, i - r)]; }
    }
    return d;
  }
  // a pattern without seams: red and green cloudy, blue fine grain, alpha blotches
  function noise(N = 256) {
    let sd = 7; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647, out = new Uint8Array(N * N * 4);
    [[3, 6], [4, 6], [32, 3], [8, 2]].forEach(([f0, oct], ch) => {
      const v = new Float32Array(N * N); let amp = 1;
      for (let o = 0, f = f0; o < oct && f <= N; o++, f *= 2, amp *= 0.55) { const G = Array.from({ length: f * f }, () => { const q = rnd() * TAU; return [Math.cos(q), Math.sin(q)]; }), dg = (i, j, x, y) => { const e = G[j * f + i]; return e[0] * x + e[1] * y; };
        for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const X = x / N * f, Y = y / N * f, i = X | 0, j = Y | 0, a = X - i, b = Y - j, u = a * a * a * (a * (a * 6 - 15) + 10), w = b * b * b * (b * (b * 6 - 15) + 10), i1 = (i + 1) % f, j1 = (j + 1) % f; v[y * N + x] += amp * mix(mix(dg(i, j, a, b), dg(i1, j, a - 1, b), u), mix(dg(i, j1, a, b - 1), dg(i1, j1, a - 1, b - 1), u), w); } }
      let lo = 1e9, hi = -1e9; for (const q of v) { lo = Math.min(lo, q); hi = Math.max(hi, q); } for (let i = 0; i < N * N; i++) out[i * 4 + ch] = 255 * (v[i] - lo) / (hi - lo);
    });
    return out;
  }

  // ---------------- shaders
  const TONE = 'vec3 tone(vec3 c){return pow(1.-exp(-c),vec3(1./2.2));}';
  const EV = 'attribute vec2 p;uniform vec3 F,X,Y;varying vec3 ray;void main(){ray=F+p.x*X+p.y*Y;gl_Position=vec4(p,0.,1.);}';
  const EF = `varying vec3 ray;uniform float H,N,time;uniform vec3 S;uniform vec2 at,b0,b1,b2,b3,b4;uniform mat3 toE,toW;uniform sampler2D nz,map;uniform vec2 px;
const float R=${R.toFixed(1)},PI=3.14159265;const vec3 BR=vec3(.0058,.0135,.0331);const float BM=.004;
${TONE}
float ch(float m){return 1./(max(m,0.)+.025*exp(-11.*max(m,0.)));}
vec3 sunAt(float h,float m){float t=(R+h)*sqrt(max(0.,1.-m*m))-R;float l=m>0.?1.:smoothstep(-6.,22.,t);return l*exp(-(BR*8.*exp(-h/8.)+BM*1.1*1.2*exp(-h/1.2))*ch(m));}
float hash(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}
// from a point to its place along and across the way of flight, exact close by
vec2 arc(vec3 P){float q=P.x/(R+H+P.y),s=P.z/R,a=q*q,c=s*s;return R*vec2(q*(1.-a*(.33333-a*(.2-a*.142857))),s*(1.+c*(.166667+c*.075)));}
void main(){
 vec3 d=normalize(ray);float b=(R+H)*d.y,c=H*(2.*R+H),D=b*b-c;bool hit=D>0.&&b<0.;
 float T1=1e9;if(hit)T1=c/(-b+sqrt(D));                       // written so that nothing cancels: exact at 10 m and at 400 km
 float top=100.,ca=(H-top)*(2.*R+H+top),Da=b*b-ca,ta=0.,tb=0.;if(Da>0.){float q=sqrt(Da);if(ca<0.){tb=b>0.?-ca/(b+q):q-b;}else if(b<0.){ta=ca/(-b+q);tb=q-b;}}
 float te=min(tb,T1);vec3 sc=vec3(0.),Tr=vec3(1.);
 if(te>ta){float mu=dot(d,S),pr=.0597*(1.+mu*mu),g=.76,pm=.1194*((1.-g*g)*(1.+mu*mu))/((2.+g*g)*pow(1.+g*g-2.*g*mu,1.5)),oR=0.,oM=0.,la=ta,rn=hash(vec3(gl_FragCoord.xy,1.))-.5;
  for(int i=0;i<16;i++){float fi=float(i);if(fi>=N)break;float u=(fi+1.)/N,t1=ta+(te-ta)*(ca<0.?u*u:u),dt=t1-la,t=la+dt*(.5+.5*rn);la=t1;
   float h=max(0.,(c+2.*b*t+t*t)/(R+sqrt(max(0.,R*R+c+2.*b*t+t*t)))),eR=exp(-h/8.)*dt,eM=exp(-h/1.2)*dt;oR+=eR*.5;oM+=eM*.5;
   vec3 up=(d*t+vec3(0.,R+H,0.))/(R+h);vec3 L=sunAt(h,dot(up,S));Tr=exp(-(BR*oR+BM*1.1*oM));sc+=Tr*L*(BR*eR*pr+BM*eM*pm);oR+=eR*.5;oM+=eM*.5;}
  Tr=exp(-(BR*oR+BM*1.1*oM));}
 vec3 col=vec3(0.);float day=smoothstep(-.12,.25,S.y);
 if(hit){vec3 P=d*T1,n=(P+vec3(0.,R+H,0.))/R;vec2 a=arc(P),p=at+a;float nl=dot(n,S);vec3 sun=20.*sunAt(0.,nl),sky=vec3(.10,.17,.30)*(smoothstep(-.12,.5,nl)*3.+.004);
  vec3 g=toE*n;vec4 n3=texture2D(nz,(b3+a)/${TILES[3].toFixed(4)}),n2=texture2D(nz,(b2+a)/${TILES[2].toFixed(5)}),n1=texture2D(nz,(b1+a)/${TILES[1].toFixed(6)}),n0=texture2D(nz,(b0+a)/${TILES[0].toFixed(7)});
  vec2 ll=vec2(atan(g.y,g.x)/6.2831853+.5,.5-asin(clamp(g.z,-1.,1.))/PI);vec4 m=texture2D(map,ll+(n3.rg-.5)*vec2(.006,.012));
  float far=smoothstep(25.,160.,length(p)),land=mix(.5-(p.x-1.6-1.6*(n2.r-.5)-.5*(n1.r-.5)-.02*p.y*p.y*(1.-far))*.4,m.r+(n3.r-.5)*.25+(n2.r-.5)*.12,far),dry=smoothstep(.25,.75,m.g+(n3.g-.5)*.4)*far,ice=smoothstep(.86,.95,abs(g.z)+(n3.r-.5)*.08);
  float w=1.-smoothstep(.47,.53,land);
  vec3 green=mix(vec3(.035,.075,.02),vec3(.10,.12,.045),n2.a*.6+n3.r*.5)*(.65+.7*n1.g),soil=mix(green,vec3(.42,.28,.15)*(.75+.5*n3.r),dry);
  soil*=.8+.4*n0.b;soil=mix(soil,vec3(.45,.38,.26),smoothstep(.60,.53,land)*(1.-far));soil=mix(soil,vec3(.75),ice);
  vec3 sea=mix(vec3(.004,.022,.05),vec3(.01,.10,.12),smoothstep(.25,.48,land))*(.9+.2*n1.r);sea=mix(sea,vec3(.6,.7,.75),ice*.9);
  col=mix(soil,sea,w)*(sun*max(nl,0.)+sky)/PI*1.6;
  vec3 wn=normalize(n+vec3(n0.r-.5,0.,n0.g-.5)*.10/(1.+T1*.05)+vec3(n1.r-.5,0.,n1.g-.5)*.08),hv=normalize(S-d);float gl=pow(max(dot(wn,hv),0.),220.);col+=w*(1.-ice)*sun*gl*.30*step(0.,nl);
  float fr=pow(1.-max(dot(-d,n),0.),5.);col+=w*fr*sky*.5;
  float nt=1.-smoothstep(-.12,.0,nl);col+=nt*(1.-w)*(1.-ice)*(1.-dry)*far*vec3(1.,.55,.2)*.35*smoothstep(.62,.8,n2.b*.5+n3.a*.6)*smoothstep(.55,.75,n1.b);
 }
 // the layer of clouds, 4 km up: seen from below, from above, and thin when close by
 float HC=4.,cc=(H-HC)*(2.*R+H+HC),Dc=b*b-cc,tc=-1.;if(Dc>0.){float q=sqrt(Dc);if(cc<0.)tc=b>0.?-cc/(b+q):q-b;else if(b<0.)tc=cc/(-b+q);}
 if(tc>0.&&tc<T1){vec3 P=d*tc,n=(P+vec3(0.,R+H,0.))/(R+HC);vec2 a=arc(P);vec4 k4=texture2D(nz,(b4+a)/${TILES[4].toFixed(4)}+vec2(.3,.1)),k3=texture2D(nz,(b3+a)/${TILES[3].toFixed(4)}+.37+(k4.gb-.5)*.35),k2=texture2D(nz,(b2+a)/${TILES[2].toFixed(5)}+.11+(k3.rg-.5)*.6),k1=texture2D(nz,(b1+a)/${TILES[1].toFixed(6)}+(k2.rg-.5)*.4);
  float nl=dot(n,S),v=k4.r*.5+k3.g*.45+k2.r*.30+k1.r*.12,cv=smoothstep(.70,.96,v)*smoothstep(0.,2.5,tc)*.92;if(H<HC)cv*=smoothstep(420.,60.,tc);
  vec3 lit=(20.*sunAt(HC,nl)*max(nl*.75+.2,0.)+vec3(.35,.5,.8)*smoothstep(-.12,.4,nl)*2.)/PI*(H<HC?.62:.82)*(1.05-.35*smoothstep(.75,1.1,v)*step(H,HC));
  if(hit)col=mix(col,lit,cv);else{vec3 Tc=exp(-(BR*8.+BM*1.3)*ch(d.y)*.5);sc=mix(sc*20.,Tc*lit+sc*20.*(1.-Tc),cv)/20.;Tr*=1.-cv;}
 }
 if(!hit){float lum=dot(sc,vec3(8.));vec3 w=toW*d*150.,q=floor(w);float s=hash(q+400.);if(s>.988){vec3 f=fract(w)-.5-(vec3(hash(q+17.),hash(q+91.),hash(q+53.))-.5)*.6;col+=smoothstep(.16,.0,length(f))*(.7+5.*fract(s*913.))*exp(-lum*14.);}
  float m=dot(d,S);col+=smoothstep(.99994,.99997,m)*300.+pow(max(m,0.),1800.)*1.5+pow(max(m,0.),160.)*.10*(.15+.85*exp(-H/20.));}
 col=col*Tr+sc*20.;gl_FragColor=vec4(tone(col*.72)+(hash(vec3(gl_FragCoord.xy,3.))-.5)/160.,1.);}`;
  // solid things: metres from the camera
  const MV = 'attribute vec3 p,n;attribute vec4 c;uniform mat4 VP;uniform mat3 M;uniform vec3 o;varying vec3 vn,vw,vc,vp;varying float vm;void main(){vp=p;vw=M*p+o;vn=M*n;vc=c.rgb;vm=c.a;gl_Position=VP*vec4(vw,1.);}';
  const MF = `varying vec3 vn,vw,vc,vp;varying float vm;uniform vec3 S,sun,sky,low,glow;uniform vec4 fire;${TONE}
void main(){vec3 v=normalize(-vw),n=normalize(vn);if(dot(n,v)<0.)n=-n;vec3 a=pow(vc,vec3(2.2));float nl=max(dot(n,S),0.),up=dot(n,vec3(0.,1.,0.))*.5+.5;vec3 h=normalize(S+v);
 vec3 c=a*(sun*nl+mix(low,sky,up))/3.14159;c+=sun*pow(max(dot(n,h),0.),vm>.5?40.:90.)*(vm>.5?.10:.035)*step(0.,dot(n,S));
 vec3 f=fire.xyz-vw;float r=length(f);c+=a*glow*fire.w*max(dot(n,f/r)*.7+.3,0.)/(1.+r*r*.004);gl_FragColor=vec4(tone(c*.72),1.);}`;
  // the flame: a round body whose width grows as the air thins; bright in the middle, soft at its edge
  const FV = 'attribute vec2 p;uniform mat4 VP;uniform mat3 M;uniform vec3 o,sz;uniform vec2 xy;uniform float y0,time;varying vec3 vn,vw;varying float v;void main(){v=p.y;float w=mix(1.,sz.z,pow(v,.6))*(1.-.75*pow(v,3.)),r=sz.x*w*(1.+.04*sin(v*40.-time*60.));vec3 q=vec3(xy.x+cos(p.x)*r,y0-v*sz.y,xy.y+sin(p.x)*r);vn=M*vec3(cos(p.x),0.,sin(p.x));vw=M*q+o;gl_Position=VP*vec4(vw,1.);}';
  const FF = 'varying vec3 vn,vw;varying float v;uniform vec3 co;uniform float pw,time;void main(){float f=abs(dot(normalize(vn),normalize(vw)));float a=pow(f,1.6)*pow(1.-v,1.5)*pw*smoothstep(0.,.03,v)*(.9+.1*sin(time*47.+v*9.));vec3 c=mix(co,vec3(1.,.95,.8),pow(f,4.)*pow(1.-v,3.)*min(1.,pw));gl_FragColor=vec4(c*a,a);}';
  const PV = 'attribute vec3 p;attribute vec4 c;attribute vec2 u;uniform mat4 VP;varying vec4 vc;varying vec2 vu;void main(){vc=c;vu=u;gl_Position=VP*vec4(p,1.);}';
  const PF = 'varying vec4 vc;varying vec2 vu;uniform sampler2D nz;void main(){float r=length(vu),n=texture2D(nz,vu*.16+vc.a*3.).r;float a=smoothstep(1.,.25,r+(n-.5)*.7)*vc.a;gl_FragColor=vec4(vc.rgb*(.82+.35*n),a);}';

  // ---------------- meshes: place, normal, colour with 1 for metal
  function mesh() {
    const v = [], tri = (a, b, c, na, nb, nc, co) => { for (const [p, n] of [[a, na], [b, nb], [c, nc]]) v.push(p[0], p[1], p[2], n[0], n[1], n[2], co[0], co[1], co[2], co[3] || 0); };
    const quad = (a, b, c, d, n, co) => { tri(a, b, c, n, n, n, co); tri(a, c, d, n, n, n, co); };
    const hex = (h, m) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255).concat(m || 0);
    const box = (x0, y0, z0, x1, y1, z1, h) => { const c = hex(h); quad([x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1], [0, 0, 1], c); quad([x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [0, 0, -1], c); quad([x1, y0, z0], [x1, y0, z1], [x1, y1, z1], [x1, y1, z0], [1, 0, 0], c); quad([x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0], [-1, 0, 0], c); quad([x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1], [0, 1, 0], c); };
    const bar = (a, b, r, h) => { const d = norm(add(b, a, -1)), s = norm(cross(d, Math.abs(d[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0])), t = cross(d, s), c = hex(h); for (let i = 0; i < 4; i++) { const an = (k) => { const q = k * TAU / 4 + 0.785; return add(add([0, 0, 0], s, Math.cos(q) * r), t, Math.sin(q) * r); }, u = an(i), w = an(i + 1); quad(add(a, u), add(a, w), add(b, w), add(b, u), norm(add(u, w)), c); } };
    const round = (x, z, prof, h, sg = 20) => { const c = hex(h); for (let i = 1; i < prof.length; i++) for (let j = 0; j < sg; j++) { const [y0, r0] = prof[i - 1], [y1, r1] = prof[i], a = j / sg * TAU, b = (j + 1) / sg * TAU, P = (r, q, y) => [x + r * Math.cos(q), y, z + r * Math.sin(q)], n = (q) => norm([Math.cos(q) * (y1 - y0), r0 - r1, Math.sin(q) * (y1 - y0)]), A0 = P(r0, a, y0), B0 = P(r0, b, y0), B1 = P(r1, b, y1), A1 = P(r1, a, y1); tri(A0, B0, B1, n(a), n(b), n(b), c); tri(A0, B1, A1, n(a), n(b), n(a), c); } };
    return { v, tri, box, bar, round };
  }
  function pad() { // our own launch pad. Metres; x east, y up, z south
    const m = mesh(), S = '#8B949B', D = '#5C666E';
    m.box(-55, 0, -45, 55, 0.6, 45, '#B9B5AA'); m.box(-55, 0, 45, -20, 0.5, 400, '#8E8B84'); m.box(-9, 0.6, 9, 9, 0.7, 70, '#6E6A64');
    for (const [x, z] of [[-5, -5], [5, -5], [-5, 5], [5, 5]]) m.box(x - 1, 0.6, z - 1, x + 1, 7.5, z + 1, D);
    m.box(-6.5, 7.2, -6.5, 6.5, 8.6, -2.6, S); m.box(-6.5, 7.2, 2.6, 6.5, 8.6, 6.5, S); m.box(-6.5, 7.2, -2.6, -2.6, 8.6, 2.6, S); m.box(2.6, 7.2, -2.6, 6.5, 8.6, 2.6, S);
    for (const [x, z] of [[-19, -5], [-19, 5], [-10, -5], [-10, 5]]) m.box(x - 0.45, 0.6, z - 0.45, x + 0.45, 72, z + 0.45, '#A8462F');
    for (let y = 6; y <= 72; y += 6) { m.box(-19.5, y - 0.35, -5.5, -9.5, y, 5.5, '#7E3A2A'); for (const z of [-5, 5]) m.bar([-19, y - 6, z], [-10, y, z], 0.22, '#A8462F'); for (const x of [-19, -10]) m.bar([x, y - 6, z0(y)], [x, y, -z0(y)], 0.22, '#A8462F'); }
    function z0(y) { return y % 12 ? 5 : -5; }
    for (const y of [28, 47, 58]) m.box(-10, y, -0.8, -3.2, y + 1.6, 0.8, D);
    for (const [x, z] of [[-42, -36], [42, -36], [42, 36]]) { m.round(x, z, [[0, 1.3], [60, 0.7], [96, 0.12]], '#D5D8D4', 8); }
    for (const [x, z, co] of [[-85, -40, '#ECEAE3'], [-85, -70, '#ECEAE3'], [80, -75, '#D8B27A']]) { const r = 11; m.round(x, z, Array.from({ length: 11 }, (_, i) => { const a = i / 10 * Math.PI; return [r + 2 - r * Math.cos(a), r * Math.sin(a)]; }), co, 24); m.round(x, z, [[0, 7], [4, 7]], D, 12); }
    m.box(-150, 0, 150, -90, 22, 230, '#C9CFD2'); m.box(-150, 22, 150, -90, 23, 230, '#6E7B84'); m.box(-88, 0, 170, -60, 9, 215, '#A9B4BA');
    for (let i = 0; i < 60; i++) { const a = i * 2.4, r = 170 + (i * 47) % 260, x = Math.cos(a) * r, z = Math.sin(a) * r; if (x > -170 && x < -20 && z > 40) continue; const h = 5 + (i * 7) % 5; m.round(x, z, [[0, 0.5], [h * 0.4, 0.4], [h * 0.4, 3.2], [h, 0]], i % 3 ? '#3F5B36' : '#4C6B3A', 7); }
    return m.v;
  }
  // our own rocket, from the same model as in "Rockets": first stage, second stage with the satellite, and the two halves of the fairing
  function rocketMeshes() {
    const core = window.RK3D.core(); core.add(window.RK3D.rockets); const out = { s1: [], s2: [], f1: [], f2: [] };
    for (const q of core.test.model('reusable').polys) {
      const n = q.n0, z = q.c[1] / 4; if (q.tag === 3 || [14, 15, 16, 23].includes(n) || (n === 17 && !q.cut)) continue;
      const to = n === 1 ? (q.c[0] > 0 ? out.f1 : out.f2) : z > 37 || n === 7 || n === 8 ? out.s2 : out.s1, k = q.p.length;
      const put = (i) => { const p = q.p[i], v = q.vn ? q.vn[i] : q.n; to.push(p[0] / 4, p[1] / 4 - PIVOT, p[2] / 4, v[0], v[1], v[2], q.co[0] / 255, q.co[1] / 255, q.co[2] / 255, q.mt === 1 ? 1 : 0); };
      for (let i = 1; i < k - 1; i++) { put(0); put(i); put(i + 1); }
    }
    return out;
  }

  // ---------------- state
  const G = { S: null, k: 0, speed: 1, pause: false, auto: false, yaw: 0.35, tip: 0.02, dist: 150, near: 1, aim: 28, keys: {}, touch: 0, map: null, path: [], smoke: [], q: 0, ms: 16, slow: 0, time: 0, frames: [], card: '' };
  const LEVELS = [[1.5, 16], [1.25, 14], [1, 12], [0.8, 10], [0.62, 8], [0.45, 7]]; // picture points per screen point, steps through the air
  let gl, P = {}, B = {}, tex = {}, el = {}, cv, last = 0;

  function setup() {
    gl = cv.getContext('webgl', { antialias: true, alpha: false, powerPreference: 'high-performance' }); if (!gl) return false;
    const prog = (vs, fs, at) => { const p = gl.createProgram(); [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].forEach(([t, s]) => { const x = gl.createShader(t); gl.shaderSource(x, 'precision highp float;' + s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS) && !gl.isContextLost()) throw new Error(gl.getShaderInfoLog(x)); gl.attachShader(p, x); }); at.forEach((a, i) => gl.bindAttribLocation(p, i, a)); gl.linkProgram(p); const u = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { const k = gl.getActiveUniform(p, i).name; u[k] = gl.getUniformLocation(p, k); } return { p, u }; };
    P = { earth: prog(EV, EF, ['p']), solid: prog(MV, MF, ['p', 'n', 'c']), flame: prog(FV, FF, ['p']), puff: prog(PV, PF, ['p', 'c', 'u']) };
    const buf = (a) => { const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(a), gl.STATIC_DRAW); return [b, a.length]; };
    G.mesh = G.mesh || Object.assign({ pad: pad() }, rocketMeshes()); B = {}; for (const k in G.mesh) B[k] = buf(G.mesh[k]);
    B.full = buf([-1, -1, 3, -1, -1, 3]); const f = []; for (let i = 0; i < 24; i++) for (let j = 0; j < 14; j++) { const a = i / 24 * TAU, b = (i + 1) / 24 * TAU, y = j / 14, z = (j + 1) / 14; f.push(a, y, b, y, b, z, a, y, b, z, a, z); } B.flame = buf(f); B.puff = [gl.createBuffer(), 0];
    const T = (unit, img, N, rep) => { const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t); if (N) gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, N, N, 0, gl.RGBA, gl.UNSIGNED_BYTE, img); else gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
      if (rep) gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, rep ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); };
    G.tx = G.tx || { nz: noise(), map: earthMap() }; T(0, G.tx.nz, 256, true); T(1, G.tx.map, 0, true); return true;
  }

  // The camera and all that is drawn, from the state between two steps. Everything here is double precision until the last subtraction.
  function scene(asp) {
    const S = G.S, o = S.old, k = o ? G.k : 1, x = o ? mix(o.x, S.x, k) : S.x, y = o ? mix(o.y, S.y, k) : S.y, ang = o ? mix(o.ang, S.ang, k) : S.ang, t = S.t - (o ? (1 - k) * A.DT : 0);
    const r = Math.hypot(x, y), U = [x / r, y / r, 0], E = [U[1], -U[0], 0], Z = [0, 0, 1], nose = [Math.sin(ang), Math.cos(ang), 0];
    const at = [x + U[0] * (PIVOT + MOUNT), y + U[1] * (PIVOT + MOUNT), 0], aim = add(at, nose, G.aim - PIVOT);
    const cp = Math.cos(G.tip), dir = add(add(add([0, 0, 0], Z, cp * Math.cos(G.yaw)), E, cp * Math.sin(G.yaw)), U, Math.sin(G.tip)); const far = G.dist * G.near; let eye = add(aim, dir, far);
    const drop = far * 0.10; eye = add(eye, U, -drop); aim.splice(0, 3, ...add(aim, U, -drop)); // the rocket a little above the middle, clear of the controls
    const low = Math.hypot(...eye) - RE; if (low < 3) eye = add(eye, U, 3 - low);
    const F = norm(add(aim, eye, -1)), Rt = norm(cross(F, U)), Up = cross(Rt, F), tan = Math.tan(24 * Math.PI / 180) * Math.max(1, 0.8 / asp);
    return { S, t, at, nose, ang, eye, F, Rt, Up, U, E, tan, asp, h: r - RE, H: Math.hypot(...eye) - RE, k };
  }
  const rel = (p, C) => [p[0] - C.eye[0], p[1] - C.eye[1], p[2] - C.eye[2]];
  function matrix(C, n, f) { const s = 1 / C.tan, a = -(f + n) / (f - n), b = -2 * f * n / (f - n), X = C.Rt, Y = C.Up, W = C.F; return [X[0] * s / C.asp, Y[0] * s, -W[0] * a, W[0], X[1] * s / C.asp, Y[1] * s, -W[1] * a, W[1], X[2] * s / C.asp, Y[2] * s, -W[2] * a, W[2], 0, 0, b, 0]; }
  const about = (a) => [Math.cos(a), -Math.sin(a), 0, Math.sin(a), Math.cos(a), 0, 0, 0, 1]; // columns: the rocket's own x, its nose, south
  // sunlight at a height, after the air: its colour, and none in the Earth's shadow
  function light(h, m) { h = Math.max(0, h / 1000); const t = (R + h) * Math.sqrt(Math.max(0, 1 - m * m)) - R, l = m > 0 ? 1 : clamp((t + 6) / 28, 0, 1), c = 1 / (Math.max(m, 0) + 0.025 * Math.exp(-11 * Math.max(m, 0))); return [0.0058, 0.0135, 0.0331].map((b) => l * 20 * Math.exp(-(b * 8 * Math.exp(-h / 8) + 0.0053 * Math.exp(-h / 1.2)) * c)); }

  function draw() {
    const [res, N] = LEVELS[G.q], dpr = Math.min(window.devicePixelRatio || 1, res), w = Math.max(1, Math.round(cv.clientWidth * dpr)), h = Math.max(1, Math.round(cv.clientHeight * dpr));
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } gl.viewport(0, 0, w, h);
    const C = scene(w / h), { S, eye } = C, re = Math.hypot(...eye), Lu = eye.map((v) => v / re), Le = norm([Lu[1], -Lu[0], 0]), Ls = cross(Le, Lu), toL = (v) => [dot(v, Le), dot(v, Lu), dot(v, Ls)];
    // the Earth and the sky
    let u = P.earth.u; gl.useProgram(P.earth.p); gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.depthMask(true);
    gl.uniform3fv(u.F, toL(C.F)); gl.uniform3fv(u.X, toL(C.Rt).map((v) => v * C.tan * C.asp)); gl.uniform3fv(u.Y, toL(C.Up).map((v) => v * C.tan)); gl.uniform1f(u.H, C.H / 1000); gl.uniform1f(u.N, N); gl.uniform3fv(u.S, toL(SUN));
    const a = mod(R * (Math.atan2(eye[0], eye[1]) - A.OMP * C.t) + ROUND / 2, ROUND) - ROUND / 2, b = R * Math.asin(eye[2] / re); gl.uniform2f(u.at, a, b); TILES.forEach((T, i) => gl.uniform2f(u['b' + i], mod(a, T), mod(b, T)));
    // the Earth's own axes: the axis stands in the plane of up and north at the pad, and the Earth turns about it
    const sl = Math.sin(A.LAT), cl = Math.cos(A.LAT), ax = [0, sl, -cl], th = A.OM * C.t - 80.6 * Math.PI / 180, q0 = [0, cl, sl], e0 = [1, 0, 0]; // q0 and e0: in the equator, under the pad and 90 degrees further east
    const X0 = add(q0.map((v) => v * Math.cos(th)), e0, -Math.sin(th)), Y0 = add(q0.map((v) => v * Math.sin(th)), e0, Math.cos(th));
    const cols = [Le, Lu, Ls]; gl.uniformMatrix3fv(u.toE, false, cols.flatMap((c) => [dot(c, X0), dot(c, Y0), dot(c, ax)])); gl.uniformMatrix3fv(u.toW, false, cols.flat());
    gl.uniform1i(u.nz, 0); gl.uniform1i(u.map, 1); attr(B.full[0], [[2, 0]], 8); gl.drawArrays(gl.TRIANGLES, 0, 3);
    // the solid things, with their own depth
    gl.enable(gl.DEPTH_TEST); gl.clear(gl.DEPTH_BUFFER_BIT); const VP = matrix(C, Math.max(0.5, G.dist * 0.02), 40000), m = dot(C.U, SUN), sun = light(C.h, m), day = clamp((m + 0.12) / 0.5, 0, 1), thin = Math.exp(-C.h / 12000);
    G.sun = sun; const base = add(C.at, C.nose, (S.k ? 33 : 0) - PIVOT);
    u = P.solid.u; gl.useProgram(P.solid.p); gl.uniformMatrix4fv(u.VP, false, VP); gl.uniform3fv(u.S, SUN); gl.uniform3fv(u.sun, sun); gl.uniform3fv(u.sky, [0.9 * thin + 0.05, 1.5 * thin + 0.06, 2.6 * thin + 0.08].map((v) => v * day * 1.3 + 0.10)); gl.uniform3fv(u.low, [1.1, 1.2, 1.3].map((v) => v * day * 0.9 + 0.06));
    gl.uniform3f(u.glow, 9, 5, 2); gl.uniform4f(u.fire, ...rel(add(base, C.nose, -8), C), S.thr && !S.k ? 1 : 0);
    const solid = (k, M, o) => { gl.uniformMatrix3fv(u.M, false, M); gl.uniform3fv(u.o, o); attr(B[k][0], [[3, 0], [3, 12], [4, 24]], 40); gl.drawArrays(gl.TRIANGLES, 0, B[k][1] / 10); };
    const pa = A.OMP * C.t, pp = [Math.sin(pa) * RE, Math.cos(pa) * RE, 0], dp = Math.hypot(...rel(pp, C)); if (dp < 30000) solid('pad', about(pa), rel(pp, C));
    const M = about(C.ang), or = rel(C.at, C); if (!S.k) solid('s1', M, or); solid('s2', M, or); if (S.fair) { solid('f1', M, or); solid('f2', M, or); }
    for (const d of S.drops) { const p = S.old && S.old.d.find((e) => e[0] === d), K = p ? C.k : 1, dx = p ? mix(p[1], d.x, K) : d.x, dy = p ? mix(p[2], d.y, K) : d.y, da = p ? mix(p[3], d.ang, K) : d.ang, r = Math.hypot(dx, dy), o = rel([dx + dx / r * (PIVOT + MOUNT), dy + dy / r * (PIVOT + MOUNT), 0], C); if (Math.hypot(...o) < 30000) solid(d.kind === 'booster' ? 's1' : d.side > 0 ? 'f1' : 'f2', about(da), o); }
    // smoke, then fire
    gl.depthMask(false); gl.enable(gl.BLEND); puffs(C, VP);
    if (S.thr > 0) {
      u = P.flame.u; gl.useProgram(P.flame.p); gl.blendFunc(gl.ONE, gl.ONE); gl.uniformMatrix4fv(u.VP, false, VP); gl.uniformMatrix3fv(u.M, false, M); gl.uniform3fv(u.o, or); gl.uniform1f(u.time, G.still ? 0 : G.time % 100); attr(B.flame[0], [[2, 0]], 8);
      const p = A.air(C.h).p / P0, one = (x, z, r, len, wide, y, co, pw) => { gl.uniform3f(u.sz, r, len, wide); gl.uniform2f(u.xy, x, z); gl.uniform1f(u.y0, y - PIVOT); gl.uniform3fv(u.co, co); gl.uniform1f(u.pw, pw); gl.drawArrays(gl.TRIANGLES, 0, B.flame[1] / 2); }, v = 1 - p;
      if (!S.k) { one(0, 0, 2.1, 38 + 60 * v * v, 1.15 + 7 * v ** 6, 0, [1, 0.42, 0.10], S.thr * (0.9 - 0.45 * v ** 4)); for (let i = 0; i < 7; i++) { const a = i / 6 * TAU, e = i < 6 ? 1.42 : 0; one(e * Math.sin(a), e * Math.cos(a), 0.5, 9 + 6 * v, 1.2 + v, 0, [1, 0.6, 0.25], S.thr * 0.7); } }
      else { one(0, 0, 1, 34, 7, 33, [0.35, 0.42, 0.75], 0.32); one(0, 0, 0.95, 9, 2.2, 33, [1, 0.6, 0.3], 0.8); }
    }
    gl.depthMask(true); gl.disable(gl.BLEND);
  }
  function attr(b, list, stride) { gl.bindBuffer(gl.ARRAY_BUFFER, b); for (let i = 0; i < 3; i++) if (list[i]) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, list[i][0], gl.FLOAT, false, stride, list[i][1]); } else gl.disableVertexAttribArray(i); }
  // smoke hangs in the air where it was left; a: angle round the turning Earth, r: height
  function puffs(C, VP) {
    const out = []; for (const s of G.smoke) { const a = s.a + A.OMP * C.t, r = RE + s.r, d = rel([Math.sin(a) * r, Math.cos(a) * r, s.z], C); out.push([dot(d, C.F), d, s]); } if (!out.length) return; out.sort((a, b) => b[0] - a[0]);
    const v = [], L = G.sun.map((c) => 1 - Math.exp(-(c * 0.085 + 0.22))); for (const [z, d, s] of out) { if (z < 2) continue; const f = s.t / s.life, sz = s.s * (1 + s.g * Math.sqrt(f)), al = s.o * (1 - f) * clamp(z / sz - 0.3, 0, 1); const P4 = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([x, y]) => [...add(add(d, C.Rt, x * sz), C.Up, y * sz), Math.pow(L[0], 0.45), Math.pow(L[1], 0.45), Math.pow(L[2], 0.45), al, x, y]); v.push(...P4[0], ...P4[1], ...P4[2], ...P4[0], ...P4[2], ...P4[3]); }
    gl.useProgram(P.puff.p); gl.uniformMatrix4fv(P.puff.u.VP, false, VP); gl.uniform1i(P.puff.u.nz, 0); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.bindBuffer(gl.ARRAY_BUFFER, B.puff[0]); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STREAM_DRAW); attr(B.puff[0], [[3, 0], [4, 12], [2, 28]], 36); gl.drawArrays(gl.TRIANGLES, 0, v.length / 9);
  }
  function smoke(dt) { // dt in flight seconds
    const S = G.S, L = A.look(S), r = Math.random, a = L.up - A.OMP * S.t; for (const s of G.smoke) { s.t += dt; s.a += s.vx * dt / RE; s.z += s.vz * dt; s.r += s.vr * dt; const q = Math.exp(-dt * 0.9); s.vx *= q; s.vz *= q; } G.smoke = G.smoke.filter((s) => s.t < s.life);
    if (S.k || S.thr < 0.15 || L.h > 14000) return; G.puff = Math.min(6, (G.puff || 0) + dt * (L.h < 250 ? 26 : 7));
    while (G.puff > 1) { G.puff--; if (G.smoke.length > 200) continue; const q = r() * TAU, v = 14 + 22 * r(); if (L.h < 250) G.smoke.push({ a: a + (r() - 0.5) * 8 / RE, r: 3 + 5 * r(), z: (r() - 0.5) * 8, vx: Math.cos(q) * v, vz: Math.sin(q) * v, vr: 1.5 + 2 * r(), t: 0, life: 9 + 7 * r(), s: 6, g: 3.2, o: 0.55 }); else G.smoke.push({ a: a - 45 * Math.sin(L.tilt) / RE, r: L.h - 45 * Math.cos(L.tilt), z: 0, vx: (r() - 0.5) * 6, vz: (r() - 0.5) * 6, vr: 0, t: 0, life: 9, s: 5, g: 2.4, o: 0.28 }); }
  }

  // ---------------- instruments
  const pen = (c) => { const r = Math.min(2, window.devicePixelRatio || 1), w = c.clientWidth, h = c.clientHeight, W = Math.round(w * r), H = Math.round(h * r); if (c.width !== W || c.height !== H) { c.width = W; c.height = H; } const g = c.getContext('2d'); g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, w, h); return [g, w, h]; };
  const OR = '#F08A3C', GREEN = '#7ADA8E', INK = '#F3F0E8', SOFT = '#B9C4D0';
  function dial(L) { // up is up and right is east, as in the picture: where the nose points, where it should, and which way the rocket flies
    const [g, w] = pen(el.dial), c = w / 2, r = c - 13, on = (a, q) => [c + Math.sin(a) * q, c - Math.cos(a) * q], S = G.S;
    g.beginPath(); g.arc(c, c, r, 0, TAU); g.fillStyle = 'rgba(10,19,34,.78)'; g.fill(); g.strokeStyle = '#43546C'; g.lineWidth = 1.5; g.stroke();
    g.beginPath(); g.moveTo(c - r, c); g.lineTo(c + r, c); g.strokeStyle = '#6F8199'; g.stroke(); g.beginPath(); g.arc(c, c, r, 0, Math.PI); g.fillStyle = 'rgba(70,110,150,.28)'; g.fill();
    for (let i = -6; i <= 6; i++) { const a = i * Math.PI / 12, [x, y] = on(a, r), [u, v] = on(a, r - (i % 2 ? 5 : 9)); g.beginPath(); g.moveTo(x, y); g.lineTo(u, v); g.stroke(); }
    if (L.V > 20) { const a = S.k ? L.path : L.wind, [x, y] = on(a, r - 16); g.beginPath(); g.arc(x, y, 4.5, 0, TAU); g.strokeStyle = INK; g.lineWidth = 2; g.stroke(); }
    if (S.help && S.phase !== 'pad' && S.phase !== 'end' && !S.seen) { const a = A.mark(S, L); g.beginPath(); g.arc(c, c, r, a - Math.PI / 2 - 0.06, a - Math.PI / 2 + 0.06); g.strokeStyle = GREEN; g.lineWidth = 7; g.stroke(); g.beginPath(); g.moveTo(...on(a, r + 1)); g.lineTo(...on(a - 0.13, r + 13)); g.lineTo(...on(a + 0.13, r + 13)); g.fillStyle = GREEN; g.fill(); }
    g.save(); g.translate(c, c); g.rotate(L.tilt); g.beginPath(); g.moveTo(0, -r + 3); g.quadraticCurveTo(7, -r + 16, 7, -r + 26); g.lineTo(7, 16); g.lineTo(12, 26); g.lineTo(-12, 26); g.lineTo(-7, 16); g.lineTo(-7, -r + 26); g.quadraticCurveTo(-7, -r + 16, 0, -r + 3); g.fillStyle = OR; g.fill(); g.strokeStyle = '#0A1322'; g.lineWidth = 1.5; g.stroke(); g.restore();
  }
  const km = (m) => (m < 9950 ? (m / 1000).toFixed(1) : Math.round(m / 1000).toLocaleString('en'));
  function map(L) {
    const [g, w, h] = pen(el.map), S = G.S, whole = G.map === null ? !!S.seen || (S.phase === 'push' && L.peri > 0) : G.map; g.font = '600 11px Inter,sans-serif'; g.lineJoin = 'round';
    if (whole) { // the Earth and the orbit from the side, to scale
      const far = Math.max(R + 700, isFinite(L.apo) ? Math.min(L.apo / 1000, 60000) + R : 3 * R), k = Math.min(w, h - 26) / 2 * 0.93 / far, cx = w / 2, cy = (h - 24) / 2 + 2, sc = (x, y) => [cx + x / 1000 * k, cy - y / 1000 * k];
      g.beginPath(); g.arc(cx, cy, R * k, 0, TAU); g.fillStyle = '#2F5F8F'; g.fill(); const sa = Math.atan2(SUN[0], SUN[1]); g.beginPath(); g.arc(cx, cy, R * k, sa + Math.PI - Math.PI / 2 - Math.PI / 2, sa + Math.PI / 2 - Math.PI / 2 + Math.PI); g.fillStyle = 'rgba(5,10,20,.55)'; g.fill();
      if (L.sma > 0) { const T = TAU * Math.sqrt(L.sma ** 3 / PHYS.MU), s = { x: S.x, y: S.y, vx: S.vx, vy: S.vy }; g.beginPath(); for (let i = 0; i <= 90; i++) { if (i) A.kepler(s, T / 90); const p = sc(s.x, s.y); g.lineTo(...p); } g.strokeStyle = GREEN; g.lineWidth = 1.6; g.stroke(); }
      const [x, y] = sc(S.x, S.y); g.beginPath(); g.arc(x, y, 4, 0, TAU); g.fillStyle = OR; g.fill(); g.fillStyle = INK; g.textAlign = 'center'; g.fillText(isFinite(L.apo) ? `Orbit: ${km(Math.max(0, L.peri))} to ${km(L.apo)} km` : 'Leaving the Earth', w / 2, h - 7);
    } else { // height against distance, with the way it would fly on without its engines
      const a0 = (x, y, t) => R * A.wrap(Math.atan2(x, y) - A.OMP * t), pts = [], s = { x: S.x, y: S.y, vx: S.vx, vy: S.vy }; let t = S.t;
      if (S.phase !== 'pad' && L.sma > 0) for (let i = 0; i < 60; i++) { const H = Math.hypot(s.x, s.y) - RE; if (H < 0 && i) break; pts.push([a0(s.x, s.y, t), H / 1000]); A.kepler(s, 12); t += 12; }
      const X = Math.max(500, a0(S.x, S.y, S.t) * 1.45), Y = Math.max(260, L.h / 1000 * 1.15), sx = (x) => 10 + x / X * (w - 20), sy = (y) => h - 20 - y / Y * (h - 34);
      g.fillStyle = 'rgba(70,110,150,.35)'; g.fillRect(0, sy(100), w, h); g.fillStyle = '#3D5B45'; g.fillRect(0, sy(0), w, h); g.setLineDash([5, 5]); g.beginPath(); g.moveTo(0, sy(200)); g.lineTo(w, sy(200)); g.strokeStyle = GREEN; g.stroke(); g.setLineDash([]); g.fillStyle = GREEN; g.textAlign = 'left'; g.fillText('200 km', 8, sy(200) - 5); g.fillStyle = SOFT; g.fillText('Space begins, about 100 km', 8, sy(100) - 5);
      g.beginPath(); for (const p of G.path) g.lineTo(sx(p[0]), sy(p[1])); g.strokeStyle = OR; g.lineWidth = 2; g.stroke(); g.setLineDash([3, 4]); g.beginPath(); for (const p of pts) g.lineTo(sx(p[0]), sy(p[1])); g.strokeStyle = INK; g.lineWidth = 1.3; g.stroke(); g.setLineDash([]);
      g.beginPath(); g.arc(sx(a0(S.x, S.y, S.t)), sy(L.h / 1000), 4, 0, TAU); g.fillStyle = OR; g.fill();
    }
  }
  function coach(L) {
    const S = G.S; if (S.phase === 'pad') return S.count ? 'Engines on. The clamps hold until they push at full strength.' : G.auto ? '' : 'Your aim: 200 km up, and 7.8 km every second sideways.';
    if (S.phase === 'up') { if (S.prop[0] <= 0) return G.auto ? 'The first stage is empty.' : 'The first stage is empty: drop it.'; if (S.t < 12) return 'Straight up first, out of the thick air.'; if (!S.tipped || S.t < 24) return G.auto ? 'Now it tips over a little, to the east.' : 'Tip over a little to the right' + (S.help ? ', to the green mark.' : ': about 7 degrees.'); return S.help ? 'Hands off now: the nose follows the wind, and gravity bends the path.' : 'Keep the nose in the wind: on the white ring.'; }
    if (S.phase === 'coast') return 'The first stage falls away. The next engine starts in a moment.';
    if (S.phase === 'push') { if (S.seen) return L.peri > A.SAFE ? 'In orbit, engine off. You keep falling, and the Earth keeps curving away.' : 'Your orbit now dips into the air.'; if (S.prop[1] <= 0) return 'No fuel left, and not fast enough to stay up.'; if (!S.on) return 'Engine off. You are not in orbit yet.'; return S.help ? (G.auto ? 'Now mostly sideways: speed keeps you up, not height.' : 'Keep the nose on the green mark. Now it is speed you need.') : L.peri > A.SAFE ? 'You are in orbit: stop the engine!' : 'Push sideways. Stop the engine once the lowest point passes 150 km.'; }
    return '';
  }
  const set = (e, s) => { if (e.textContent !== s) e.textContent = s; }, mm = (t) => Math.floor(t / 60) + ':' + String(Math.floor(t % 60)).padStart(2, '0');
  function panel() {
    const S = G.S, L = A.look(S), n = A.next(S), cap = S.k ? S.R.s2.prop : S.R.s1.prop; dial(L); map(L);
    set(el.time, S.phase === 'pad' ? (S.count ? 'T − ' + Math.ceil(3 - S.count) : 'Ready') : 'T + ' + mm(S.t)); set(el.hv, km(Math.max(0, L.h)) + ' km'); set(el.vv, (L.vh / 1000).toFixed(1) + ' km/s'); set(el.fv, Math.round(S.prop[S.k] / cap * 100) + '%'); set(el.fl, S.k ? 'Fuel, stage 2' : 'Fuel, stage 1');
    el.hb.style.width = clamp(L.h / A.GOAL * 100, 0, 100) + '%'; el.vb.style.width = clamp(L.vh / L.vc * 100, 0, 100) + '%'; el.fb.style.width = S.prop[S.k] / cap * 100 + '%';
    set(el.say, coach(L)); el.go.hidden = !n || G.auto; if (n) set(el.go, { launch: 'Launch', drop: 'Drop the first stage', engine: S.on ? 'Stop the engine' : 'Start the engine' }[n]); el.go.classList.toggle('quiet', n === 'engine');
    set(el.speed, 'Time ×' + G.speed); set(el.pause, G.pause ? 'Go on' : 'Pause'); el.help.setAttribute('aria-pressed', S.help); set(el.help, S.help ? 'Help: on' : 'Help: off'); el.help.disabled = G.auto; el.show.setAttribute('aria-pressed', G.auto); set(el.show, G.auto ? 'Let me fly' : 'Show me');
    const c = S.seen && L.peri > A.SAFE ? 'orbit' : S.phase === 'end' ? S.end : S.k && S.prop[1] <= 0 && !S.seen ? 'dry' : '';
    if (c && c !== G.card) { G.card = c; el.card.hidden = false; const T = { orbit: ['You are in orbit!', `After ${mm(S.seen)} you circle the Earth between ${km(L.peri)} and ${km(L.apo)} km up, once every ${Math.round(TAU * Math.sqrt(L.sma ** 3 / PHYS.MU) / 60)} minutes. ${(S.prop[1] / 1000).toFixed(1)} t of fuel is left.`], ground: ['It came back down', 'The rocket fell back to the ground. Go straight up at first, then tip over only a little.'], air: ['It fell back into the air', 'It was not fast enough sideways to stay up. Tip over a little less at the start, or drop the empty stage sooner.'], dry: ['Out of fuel', `At ${(L.vh / 1000).toFixed(1)} km/s it is too slow to stay up, or its path dips into the air. Keep the nose closer to the mark next time.`] }[c]; set(el.ct, T[0]); set(el.cp, T[1]); el.look.hidden = c === 'ground' || c === 'air'; set(el.look, c === 'orbit' ? 'Look around' : 'Watch it fall'); }
  }

  // ---------------- running
  const reset = () => { G.S = A.start(); G.S.help = G.help !== false; G.speed = 1; G.path = [[0, 0]]; G.smoke = []; G.card = ''; G.k = 1; G.aim = 28; G.near = 1; G.dist = 150; G.yaw = 0.35; G.tip = 0.02; G.map = null; G.pause = false; if (el.card) el.card.hidden = true; };
  function go() { const n = A.next(G.S); if (n === 'launch') A.act.launch(G.S); else if (n === 'drop') A.act.drop(G.S); else if (n === 'engine') A.act.engine(G.S); if (G.speed > 10) G.speed = 1; }
  const speeds = () => (A.coasting(G.S) ? [1, 10, 100, 500] : [1, 4, 10]);
  const faster = () => { const l = speeds(); G.speed = l[(l.indexOf(G.speed) + 1) % l.length]; };
  const view = () => { G.v = ((G.v || 0) + 1) % 4; [G.yaw, G.tip, G.dist] = [[0.35, 0.02, 150], [-1.35, 0.14, 120], [0.6, 0.9, 160], [0.2, -0.35, 110]][G.v]; };
  function move(dt) {
    const S = G.S; if (G.pause || S.phase === 'end') return; if (!speeds().includes(G.speed)) G.speed = Math.min(G.speed, 10) === 4 && A.coasting(S) ? 10 : A.coasting(S) ? 10 : 1;
    const hand = (G.keys.right ? 1 : 0) - (G.keys.left ? 1 : 0) + G.touch; if (!G.auto) S.cmd.turn = clamp(hand, -1, 1); if (hand && G.speed > 10) G.speed = 10;
    const t0 = S.t + S.count; G.k = A.advance(S, dt, G.speed, G.auto ? A.pilot : null); const ft = S.t + S.count - t0; if (G.auto && S.seen) { G.auto = false; S.cmd.turn = 0; }
    smoke(Math.min(ft, 1)); const L = A.look(S), a = R * A.wrap(L.up - A.OMP * S.t), z = G.path[G.path.length - 1]; if (!S.seen && Math.hypot(a - z[0], L.h / 1000 - z[1]) > 1.5) G.path.push([a, L.h / 1000]);
    const ease = 1 - Math.exp(-dt * 0.8); G.aim += ((S.k ? 46 : 28) - G.aim) * ease; G.near += ((S.k && S.t - S.sepT > 8 ? 0.55 : 1) - G.near) * ease;
  }
  function tick(now) {
    requestAnimationFrame(tick); const raw = now - last, dt = clamp(raw / 1000, 0, 0.1); last = now; if (!gl || gl.isContextLost()) return; G.time += dt;
    move(dt); draw(); if ((G.n = (G.n || 0) + 1) % 4 === 0) panel();
    if (raw < 200) { G.frames.push(raw); if (G.frames.length > 600) G.frames.shift(); G.ms += (raw - G.ms) * 0.05; G.slow = G.ms > 24 ? G.slow + dt : 0; if (G.slow > 1.5 && G.q < LEVELS.length - 1 && !G.fix) { G.q++; G.slow = 0; G.ms = 16; } }
    if (el.fps && G.n % 20 === 0) el.fps.textContent = `${G.ms.toFixed(1)} ms · ${cv.width}×${cv.height} · level ${G.q}`;
  }
  function start(root) {
    for (const e of root.querySelectorAll('[data-e]')) el[e.dataset.e] = e; cv = el.view; reset(); G.still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!setup()) { el.none.hidden = false; return; }
    cv.addEventListener('webglcontextlost', (e) => { e.preventDefault(); G.pause = true; }); cv.addEventListener('webglcontextrestored', () => { setup(); });
    const K = { ArrowLeft: 'left', ArrowRight: 'right', a: 'left', d: 'right' };
    addEventListener('keydown', (e) => { if (e.metaKey || e.ctrlKey || e.altKey) return; const k = K[e.key]; if (k) { G.keys[k] = true; e.preventDefault(); } else if (e.repeat) return; else if (e.key === ' ' && !(e.target.closest && e.target.closest('button'))) { go(); e.preventDefault(); } else if (e.key === 't') faster(); else if (e.key === 'p') G.pause = !G.pause; else if (e.key === 'v') view(); });
    addEventListener('keyup', (e) => { const k = K[e.key]; if (k) G.keys[k] = false; }); addEventListener('blur', () => { G.keys = {}; G.touch = 0; }); document.addEventListener('visibilitychange', () => { if (document.hidden && G.S.phase !== 'pad' && !G.S.seen) G.pause = true; });
    for (const [e, d] of [[el.left, -1], [el.right, 1]]) { e.addEventListener('pointerdown', (ev) => { G.touch = d; e.setPointerCapture(ev.pointerId); ev.preventDefault(); }); for (const k of ['pointerup', 'pointercancel', 'lostpointercapture']) e.addEventListener(k, () => { if (G.touch === d) G.touch = 0; }); e.addEventListener('contextmenu', (ev) => ev.preventDefault()); }
    el.go.onclick = go; el.speed.onclick = faster; el.pause.onclick = () => { G.pause = !G.pause; }; el.viewb.onclick = view; el.help.onclick = () => { G.help = G.S.help = !G.S.help; }; el.again.onclick = el.restart.onclick = () => { G.auto = false; reset(); }; el.look.onclick = () => { el.card.hidden = true; }; el.map.onclick = () => { G.map = G.map === null ? !(G.S.seen || A.look(G.S).peri > 0) : !G.map; };
    el.show.onclick = () => { if (!G.auto && (G.S.phase === 'end' || G.S.seen)) reset(); G.auto = !G.auto; G.S.cmd.turn = 0; el.card.hidden = true; };
    const P2 = new Map(); let pinch = 0; cv.addEventListener('pointerdown', (e) => { P2.set(e.pointerId, [e.clientX, e.clientY]); cv.setPointerCapture(e.pointerId); pinch = 0; }); const off = (e) => { P2.delete(e.pointerId); pinch = 0; }; cv.addEventListener('pointerup', off); cv.addEventListener('pointercancel', off);
    const zoom = (k) => { G.dist = clamp(G.dist * k, 45, 1200); };
    cv.addEventListener('pointermove', (e) => { const p = P2.get(e.pointerId); if (!p) return; const dx = e.clientX - p[0], dy = e.clientY - p[1]; P2.set(e.pointerId, [e.clientX, e.clientY]); if (P2.size > 1) { const [a, b] = [...P2.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch) zoom(pinch / d); pinch = d; } else { G.yaw -= dx * 0.006; G.tip = clamp(G.tip + dy * 0.005, -1.4, 1.5); } });
    cv.addEventListener('wheel', (e) => { zoom(Math.exp(e.deltaY * 0.0012)); e.preventDefault(); }, { passive: false });
    last = performance.now(); requestAnimationFrame(tick);
  }
  // for tests and measuring: fly on by itself to a moment, and time the picture with the graphics chip made to finish each one
  function fly(to) { while (G.S.t < to && G.S.phase !== 'end' && !G.S.seen) { A.pilot(G.S); A.step(G.S); if (G.path.length < 3000 && G.S.t % 1 < A.DT) { const L = A.look(G.S); G.path.push([R * A.wrap(L.up - A.OMP * G.S.t), L.h / 1000]); } } G.S.old = null; G.S.cmd.turn = 0; G.aim = G.S.k ? 46 : 28; G.near = G.S.k && G.S.t - G.S.sepT > 8 ? 0.55 : 1; return G.S.t; }
  function probe(n = 40) { const px = new Uint8Array(4), done = () => gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); draw(); done(); const t = performance.now(); for (let i = 0; i < n; i++) { G.time += 0.01; draw(); done(); } const all = (performance.now() - t) / n, c = performance.now(); for (let i = 0; i < n; i++) A.step(Object.assign({}, G.S)); return { ms: +all.toFixed(2), step: +((performance.now() - c) / n).toFixed(4), w: cv.width, h: cv.height }; }
  return { start, G, fly, probe, scene, matrix, rel, reset, LEVELS };
})();
