// Let's go to space!: the exercises, the picture, the instruments and the controls round the flight in ascent.js. WebGL, no library.
// Published by tools/game/launch.py as game/launch.js, and fetched only when a visitor opens an exercise. t, tf, nf: the page's words.
// Two passes. First the Earth, its air, clouds and the stars, worked out for each pixel from the camera's height, so there is no ground to
// shake and no far end. Then the rocket and the pad with a depth range of their own, in metres from the camera. Places are double precision
// in here; the graphics chip only ever gets small numbers. Frames: world as in ascent.js with z south; L (east, up, south) under the camera.
const LAUNCH = (() => {
  const A = ASCENT, B0 = BACK, M0 = MOON, { RE, P0 } = PHYS, clamp = A.clamp, R = RE / 1000, TAU = 2 * Math.PI, ROUND = TAU * R;
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const norm = (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }, add = (a, b, k = 1) => [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k];
  const mod = (a, b) => a - b * Math.floor(a / b), mix = (a, b, t) => a + (b - a) * t;
  const TILES = [66000, 6600, 660, 66, 10].map((n) => ROUND / n);       // sizes of the pattern, km; each fits round the Earth a whole number of times
  const PIVOT = 25, MOUNT = 9;                                          // the rocket turns about 25 m above its nozzles, which stand 9 m above the ground
  let SUN = norm([0.62, 0.62, 0.48]);                                   // morning at the pad: the sun in the south-east
  // In orbit an exercise chooses its own time of day, so that what matters happens in the light: a degrees east of the start stands the sun.
  // On the Moon the sun stands low behind the camera, as it did for the Apollo crews: long shadows show the craters. Here everything is drawn round the Moon.
  const NOON = norm([-0.62, 0.42, 0.6]), RISE = 3.2, KM = M0.RM / 1000, MROUND = TAU * KM, MTILES = [300, 38, 4.6, 0.52, 0.062].map((T) => MROUND / Math.round(MROUND / T)), EARTH = norm([0.1, 0.24, -0.96]);
  const orb = (S) => (S.world ? M0.RM : RE), spin = (S) => (S.world ? 0 : A.OMP), rise = (S) => (S.world ? RISE : PIVOT + MOUNT);
  const MORNING = SUN, sunFor = (S, a) => { if (a == null) return MORNING; const q = Math.atan2(S.x, S.y) + a * Math.PI / 180; return norm([Math.sin(q), Math.cos(q), 0.42]); };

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

  // the Moon's face: craters of every size on a tile without seams. Red and green: how it slopes, blue: how light the dust is, alpha: large patches
  function craters(N = 512) {
    let sd = 11; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647, H = new Float32Array(N * N), W = new Float32Array(N * N);
    for (let i = 0; i < 1500; i++) { const r = Math.min(62, 1.7 / Math.sqrt(rnd() + 0.0007)), cx = rnd() * N, cy = rnd() * N, d = r * (0.1 + 0.16 * rnd()), young = rnd() < 0.1 ? 0.5 : 0, k = Math.ceil(r * 2.1);
      for (let y = -k; y <= k; y++) for (let x = -k; x <= k; x++) { const q = Math.hypot(x, y) / r; if (q > 2.1) continue; const j = ((Math.floor(cy) + y + N) % N) * N + (Math.floor(cx) + x + N) % N; if (q < 1) H[j] = H[j] * (1 - 0.75 * (1 - q * q)) + d * (1.25 * q * q - 1); else H[j] += d * 0.25 * ((2.1 - q) / 1.1) ** 2; if (young) W[j] = Math.max(W[j], young * (1 - q / 2.1)); } }
    const out = new Uint8Array(N * N * 4), nz = G.tx.nz, at = (x, y) => H[((y + N) % N) * N + (x + N) % N];
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const i = y * N + x, z = ((y >> 1) * 256 + (x >> 1)) * 4, gr = (nz[(y % 256 * 256 + x % 256) * 4 + 2] - 128) / 128; out[i * 4] = clamp(127 + 120 * ((at(x + 1, y) - at(x - 1, y)) / 2 + gr * 0.05), 0, 255); out[i * 4 + 1] = clamp(127 + 120 * ((at(x, y + 1) - at(x, y - 1)) / 2 + gr * 0.05), 0, 255); out[i * 4 + 2] = clamp(120 + 34 * gr + 130 * W[i], 0, 255); out[i * 4 + 3] = nz[z]; }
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
 if(hit){vec3 P=d*T1,n=(P+vec3(0.,R+H,0.))/R;vec2 a=arc(P),p=at+a;float nl=dot(n,S);vec3 sun=20.*sunAt(0.,nl),sky=vec3(.10,.17,.30)*(smoothstep(-.12,.5,nl)*3.+.48*(1.-smoothstep(-.12,.1,nl))+.004);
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
  float nt=1.-smoothstep(-.12,.0,nl);col+=nt*(1.-w)*(1.-ice)*(1.-dry)*far*vec3(1.,.60,.26)*.8*smoothstep(.58,.8,n2.b*.5+n3.a*.6)*smoothstep(.55,.75,n1.b);
 }
 // the layer of clouds, 4 km up: seen from below, from above, and thin when close by
 float HC=4.,cc=(H-HC)*(2.*R+H+HC),Dc=b*b-cc,tc=-1.;if(Dc>0.){float q=sqrt(Dc);if(cc<0.)tc=b>0.?-cc/(b+q):q-b;else if(b<0.)tc=cc/(-b+q);}
 if(tc>0.&&tc<T1){vec3 P=d*tc,n=(P+vec3(0.,R+H,0.))/(R+HC);vec2 a=arc(P);vec4 k4=texture2D(nz,(b4+a)/${TILES[4].toFixed(4)}+vec2(.3,.1)),k3=texture2D(nz,(b3+a)/${TILES[3].toFixed(4)}+.37+(k4.gb-.5)*.35),k2=texture2D(nz,(b2+a)/${TILES[2].toFixed(5)}+.11+(k3.rg-.5)*.6),k1=texture2D(nz,(b1+a)/${TILES[1].toFixed(6)}+(k2.rg-.5)*.4);
  float nl=dot(n,S),v=k4.r*.5+k3.g*.45+k2.r*.30+k1.r*.12,cv=smoothstep(.70,.96,v)*smoothstep(0.,2.5,tc)*.92;if(H<HC)cv*=smoothstep(420.,60.,tc);
  vec3 lit=(20.*sunAt(HC,nl)*max(nl*.75+.2,0.)+vec3(.35,.5,.8)*(smoothstep(-.12,.4,nl)*2.+.24*(1.-smoothstep(-.12,.1,nl))))/PI*(H<HC?.62:.82)*(1.05-.35*smoothstep(.75,1.1,v)*step(H,HC));
  if(hit)col=mix(col,lit,cv);else{vec3 Tc=exp(-(BR*8.+BM*1.3)*ch(d.y)*.5);sc=mix(sc*20.,Tc*lit+sc*20.*(1.-Tc),cv)/20.;Tr*=1.-cv;}
 }
 if(!hit){float lum=dot(sc,vec3(8.));vec3 w=toW*d*150.,q=floor(w);float s=hash(q+400.);if(s>.988){vec3 f=fract(w)-.5-(vec3(hash(q+17.),hash(q+91.),hash(q+53.))-.5)*.6;col+=smoothstep(.16,.0,length(f))*(.7+5.*fract(s*913.))*exp(-lum*14.);}
  float m=dot(d,S);col+=smoothstep(.99994,.99997,m)*300.+pow(max(m,0.),1800.)*1.5+pow(max(m,0.),160.)*.10*(.15+.85*exp(-H/20.));}
 col=col*Tr+sc*20.;gl_FragColor=vec4(tone(col*.72)+(hash(vec3(gl_FragCoord.xy,3.))-.5)/160.,1.);}`;
  // The Moon: no air, so a black sky, hard light, and the Earth in it. What the ground looks like (soil) is shared with the landing place below.
  const DUST = `uniform vec3 S;uniform vec2 b0,b1,b2,b3,b4;uniform float H;uniform sampler2D mn;const float R=${KM.toFixed(1)};
${TONE}
vec2 arc(vec3 P){float q=P.x/(R+H+P.y),s=P.z/R,a=q*q,c=s*s;return R*vec2(q*(1.-a*(.33333-a*(.2-a*.142857))),s*(1.+c*(.166667+c*.075)));}
vec3 soil(vec2 a,vec3 n,float T){vec4 q0=texture2D(mn,(b0+a)/${MTILES[0].toFixed(5)}),q1=texture2D(mn,(b1+a).yx/${MTILES[1].toFixed(6)}),q2=texture2D(mn,(b2+a)/${MTILES[2].toFixed(7)}),q3=texture2D(mn,(b3+a).yx/${MTILES[3].toFixed(8)}),q4=texture2D(mn,(b4+a)/${MTILES[4].toFixed(9)});
 vec2 g=(q0.rg-.5)*.7+(q1.gr-.5)*.85+(q2.rg-.5)*.8+(q3.gr-.5)*.5+(q4.rg-.5)*.45;n=normalize(n-vec3(g.x,0.,g.y)*1.5);
 float nl=max(dot(n,S),0.),al=mix(.085,.2,smoothstep(.3,.7,q0.a*.65+q1.a*.35))*(.55+.32*(q0.b+q1.b)+.3*q2.b+.25*q3.b);return vec3(1.,.985,.95)*al*(20.*pow(nl,1.25)+.16)/3.1416*1.2;}`;
  const YF = `varying vec3 ray;uniform vec3 Ed;uniform sampler2D nz;${DUST}
void main(){vec3 d=normalize(ray);float b=(R+H)*d.y,c=H*(2.*R+H),D=b*b-c;vec3 col=vec3(0.);
 if(D>0.&&b<0.){float T=c/(-b+sqrt(D));vec3 P=d*T;col=soil(arc(P),(P+vec3(0.,R+H,0.))/R,T);}
 else{float m=dot(d,Ed),r=sqrt(max(0.,2.*(1.-m)))/.0205;if(m>0.&&r<1.06){vec3 X=normalize(cross(vec3(0.,1.,0.),Ed)),Y=cross(Ed,X);vec2 e=vec2(dot(d,X),dot(d,Y))/.0205;vec3 n=normalize(e.x*X+e.y*Y-sqrt(max(0.,1.-min(r*r,1.)))*Ed);
  vec4 q=texture2D(nz,e*.16+.2),k=texture2D(nz,e*.34+q.rg*.3);vec3 s=mix(vec3(.02,.10,.30),vec3(.16,.17,.07),smoothstep(.55,.62,q.r));s=mix(s,vec3(.85),smoothstep(.5,.72,k.g));s=mix(s,vec3(.3,.5,.9),.35*pow(min(r,1.),4.));
  col=s*(6.*max(dot(n,S),0.)+.02)*smoothstep(1.03,.97,r)+vec3(.15,.35,.8)*smoothstep(1.06,.99,r)*step(.97,r)*max(dot(n,S),0.);}}
 gl_FragColor=vec4(tone(col*.72),1.);}`;
  // the landing place has real hills and craters; toW turns the camera's own directions (east, up, south) into those of the picture
  const GV = 'attribute vec3 p,n;uniform mat4 VP;uniform vec3 o;varying vec3 vn,vw;void main(){vw=p+o;vn=n;gl_Position=VP*vec4(vw,1.);}';
  const GF = `varying vec3 vn,vw;uniform mat3 toW;${DUST}
void main(){vec3 P=vw*toW/1000.;gl_FragColor=vec4(tone(soil(arc(P),normalize(vn*toW),length(P))*.72),1.);}`;
  // the shadow of the lander: the lander itself, pressed flat onto the ground along the light
  const SV = 'attribute vec3 p;uniform mat4 VP;uniform mat3 M;uniform vec3 o,S,U,g;void main(){vec3 q=M*p+o;q-=S*(dot(q-g,U)/dot(S,U));gl_Position=VP*vec4(q,1.);}', SF = 'uniform vec3 co;void main(){gl_FragColor=vec4(co,1.);}';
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
    const round = (x, z, prof, h, sg = 20, from = 0, turn = TAU) => { const c = hex(h); for (let i = 1; i < prof.length; i++) for (let j = 0; j < sg; j++) { const [y0, r0] = prof[i - 1], [y1, r1] = prof[i], a = from + j / sg * turn, b = from + (j + 1) / sg * turn, P = (r, q, y) => [x + r * Math.cos(q), y, z + r * Math.sin(q)], n = (q) => norm([Math.cos(q) * (y1 - y0), r0 - r1, Math.sin(q) * (y1 - y0)]), A0 = P(r0, a, y0), B0 = P(r0, b, y0), B1 = P(r1, b, y1), A1 = P(r1, a, y1); tri(A0, B0, B1, n(a), n(b), n(b), c); tri(A0, B1, A1, n(a), n(b), n(a), c); } };
    return { v, tri, quad, box, bar, round };
  }
  function pad(r0, len) { // our own launch pad, made to fit the rocket (r0 its radius). Metres; x east, y up, z south
    const m = mesh(), arms = mesh(), g = Math.max(2.6, r0 + 0.4), w = g + 3.9, tx = -Math.max(10, r0 + 6), top = Math.max(48, Math.ceil((len + 15) / 6) * 6), S = '#8B949B', D = '#5C666E';
    m.box(-55, 0, -45, 55, 0.6, 45, '#B9B5AA'); m.box(-55, 0, 45, -20, 0.5, 400, '#8E8B84'); m.box(-9, 0.6, 9, 9, 0.7, 70, '#6E6A64');
    for (const [x, z] of [[-g - 2.4, -g - 2.4], [g + 2.4, -g - 2.4], [-g - 2.4, g + 2.4], [g + 2.4, g + 2.4]]) m.box(x - 1, 0.6, z - 1, x + 1, 7.5, z + 1, D);
    m.box(-w, 7.2, -w, w, 8.6, -g, S); m.box(-w, 7.2, g, w, 8.6, w, S); m.box(-w, 7.2, -g, -g, 8.6, g, S); m.box(g, 7.2, -g, w, 8.6, g, S);
    for (const [x, z] of [[tx - 9, -5], [tx - 9, 5], [tx, -5], [tx, 5]]) m.box(x - 0.45, 0.6, z - 0.45, x + 0.45, top, z + 0.45, '#A8462F');
    for (let y = 6; y <= top; y += 6) { const q = y % 12 ? 5 : -5; m.box(tx - 9.5, y - 0.35, -5.5, tx + 0.5, y, 5.5, '#7E3A2A'); for (const z of [-5, 5]) m.bar([tx - 9, y - 6, z], [tx, y, z], 0.22, '#A8462F'); for (const x of [tx - 9, tx]) m.bar([x, y - 6, q], [x, y, -q], 0.22, '#A8462F'); }
    for (const f of [0.33, 0.67, 0.86]) { const y = MOUNT + len * f; arms.box(tx - 5, y, -0.8, -r0 - 0.9, y + 1.6, 0.8, D); arms.box(-r0 - 1.3, y - 0.4, -1.3, -r0 - 0.6, y + 2, 1.3, '#E2DFD5'); }
    // people's things, to show how large it all is: a road with cars, a fence, a flag, and a truck near the tower
    m.box(-400, 0, 246, 60, 0.12, 254, '#5B5E60'); [[-130, '#B4452F'], [-122, '#E7E4DA'], [-108, '#3E6A94'], [-60, '#E7E4DA'], [20, '#D7A33C']].forEach(([x, c]) => { m.box(x, 0.4, 240, x + 4.4, 1.2, 241.8, c); m.box(x + 0.9, 1.2, 240.1, x + 3.4, 1.8, 241.7, '#2A3440'); });
    m.box(28, 0.9, 22, 36, 3.8, 24.5, '#E7E4DA'); m.box(36.3, 0.9, 22, 38.6, 3, 24.5, '#D7A33C'); for (let x = -140; x <= 140; x += 14) m.box(x, 0, 120, x + 0.2, 2.4, 120.2, '#9AA2A6'); m.round(-56, 60, [[0, 0.15], [16, 0.1]], '#D5D8D4', 6); m.box(-56, 13, 59.95, -51, 16, 60.05, '#F08A3C');
    for (const [x, z] of [[-42, -36], [42, -36], [0, -62]]) { m.round(x, z, [[0, 1.3], [60, 0.7], [96, 0.12]], '#D5D8D4', 8); }
    for (const [x, z, co] of [[-85, -40, '#ECEAE3'], [-85, -70, '#ECEAE3'], [80, -75, '#D8B27A']]) { const r = 11; m.round(x, z, Array.from({ length: 11 }, (_, i) => { const a = i / 10 * Math.PI; return [r + 2 - r * Math.cos(a), r * Math.sin(a)]; }), co, 24); m.round(x, z, [[0, 7], [4, 7]], D, 12); }
    m.box(-150, 0, 150, -90, 22, 230, '#C9CFD2'); m.box(-150, 22, 150, -90, 23, 230, '#6E7B84'); m.box(-88, 0, 170, -60, 9, 215, '#A9B4BA');
    for (let i = 0; i < 60; i++) { const a = i * 2.4, r = 170 + (i * 47) % 260, x = Math.cos(a) * r, z = Math.sin(a) * r; if (x > -170 && x < -20 && z > 40) continue; const h = 5 + (i * 7) % 5; m.round(x, z, [[0, 0.5], [h * 0.4, 0.4], [h * 0.4, 3.2], [h, 0]], i % 3 ? '#3F5B36' : '#4C6B3A', 7); }
    return { pad: m.v, arms: arms.v };
  }
  // the ship the first stage lands on. Its deck lies where the feet of the legs come down
  function barge() {
    const m = mesh(), D = MOUNT - 1.15; m.box(-45, -3, -24, 45, D - 0.6, 24, '#39444E'); m.box(-48, D - 0.6, -27, 48, D, 27, '#59646B');
    for (const [r, w, c] of [[17, 1, '#F1EFE8'], [9, 0.8, '#F08A3C']]) for (let i = 0; i < 40; i++) { const p = (j, q) => [Math.cos(j / 40 * TAU) * q, D + 0.06, Math.sin(j / 40 * TAU) * q], n = parseInt(c.slice(1), 16), co = [(n >> 16) / 255, (n >> 8 & 255) / 255, (n & 255) / 255, 0]; m.quad(p(i, r), p(i + 1, r), p(i + 1, r + w), p(i, r + w), [0, 1, 0], co); }
    for (const x of [-44, 40]) for (const z of [-24, 14]) m.box(x, D, z, x + 5, D + 3.4, z + 10, x < 0 ? '#C9CFD2' : '#3E6A94'); for (const z of [-26.6, 26.4]) m.box(-48, D, z, 48, D + 1.1, z + 0.2, '#8B949B'); m.round(-43, -8, [[D, 0.3], [D + 12, 0.15]], '#D5D8D4', 6);
    return m.v;
  }
  // the four legs of the first stage, q from 0 (folded) to 1 (out)
  function legs(q) {
    const m = mesh(), a = q * 1.93, w = '#2B4356'; for (let i = 0; i < 4; i++) { const c = Math.cos(i / 4 * TAU), s = Math.sin(i / 4 * TAU), P = (r, y) => [r * c, y, r * s], foot = [2.35 + Math.sin(a) * 8.9, 1.9 + Math.cos(a) * 8.9]; m.bar(P(2.35, 1.9), P(...foot), 0.42, w); if (q > 0.05) { m.bar(P(2.2, 8.5), P(...foot), 0.2, '#A9B4BA'); m.box(...P(foot[0], 0).map((v, k) => (k === 1 ? foot[1] - 0.3 : v - 0.8)), ...P(foot[0], 0).map((v, k) => (k === 1 ? foot[1] + 0.05 : v + 0.8)), '#3A4650'); } }
    lower(m.v); return m.v;
  }
  function stage1() { const o = ours(true); return { mesh: { s0: o.mesh.s0, ship: barge() }, base: [0], fire: [1.1], bells: 1, r: 2.2, len: 37, aim: [18], key: 'back', size: 0.75 }; }
  // our own capsule for four people, behind it the service module; the middle of the capsule is what the camera turns about
  function capsule() {
    const c = mesh(), m = mesh(), y = 23.4; m.round(0, 0, [[18.4, 0.75], [19.2, 0.45], [19.6, 0.2]], '#8D6D52', 18); m.round(0, 0, [[19.6, 0], [19.6, 1.8], [y - 0.1, 1.8], [y - 0.1, 0]], '#E7E4DA', 32); m.round(0, 0, [[20.4, 1.82], [20.9, 1.82]], '#2B4356', 32);
    for (const w of [-1, 1]) for (let i = 0; i < 3; i++) { const a = w * (2.1 + i * 2), b = w * (3.95 + i * 2); m.box(Math.min(a, b), 20.6, -0.05, Math.max(a, b), 22.6, 0.05, '#27477E'); } m.box(-2.2, 21.5, -0.1, 2.2, 21.7, 0.1, '#A9B4BA');
    c.round(0, 0, [[y, 0], [y + 0.06, 0.8], [y + 0.22, 1.4], [y + 0.42, 1.8], [y + 0.6, 1.9]], '#5A4032', 36); c.round(0, 0, [[y + 0.6, 1.9], [y + 0.75, 1.88], [y + 2.9, 0.85]], '#F1EFE8', 36); c.round(0, 0, [[y + 2.9, 0.85], [y + 3.3, 0.8], [y + 3.3, 0]], '#A9B4BA', 28);
    for (const q of [0.5, 1.25, 2.6, 3.7, 5.2]) { const P = (dq, h) => { const r = 1.9 - (h - 0.7) * 0.468 + 0.02; return [Math.cos(q + dq) * r, y + h, Math.sin(q + dq) * r]; }; c.quad(P(-0.16, 1.4), P(0.16, 1.4), P(0.14, 2), P(-0.14, 2), norm([Math.cos(q), 0.45, Math.sin(q)]), [0.09, 0.14, 0.2, 1]); }
    const u = mesh(); for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + 0.4, x = Math.cos(a) * 11, z = Math.sin(a) * 11, R0 = 10.5, top = 66; const prof = Array.from({ length: 7 }, (_, i) => { const e = i / 6 * 1.45; return [top + R0 * 0.62 * Math.sin(e), R0 * Math.cos(e)]; });
      for (let j = 0; j < 12; j++) u.round(x, z, prof, j % 2 ? '#F1EFE8' : '#F08A3C', 3, j / 12 * TAU, TAU / 12); for (let j = 0; j < 12; j++) { const e = j / 12 * TAU; u.bar([x + Math.cos(e) * R0, top, z + Math.sin(e) * R0], [0, 27, 0], 0.045, '#D5D8D4'); } }
    for (const q of [c, m, u]) lower(q.v); return { mesh: { s0: m.v, s1: c.v, chute: u.v }, base: [18.4, 23.4], fire: [0.3, 1], bells: 0, r: 1.9, len: 9, aim: [23.5, 25], key: 'cap', size: 0.2 };
  }
  // the lander: the same model as in "Rockets", the soles of its feet at the height the physics gives
  function lem() {
    const core = window.RK3D.core(), out = []; if (!core.has('lander')) core.add(window.RK3D.lander);
    for (const q of core.test.model('lander').polys) { if (q.cap) continue; if (q.co[2] > q.co[0] + 60) q.co = [213, 216, 210]; const put = (i) => { const p = q.p[i], v = q.vn ? q.vn[i] : q.n; out.push(p[0] / 22, p[1] / 22 - RISE, p[2] / 22, v[0], v[1], v[2], q.co[0] / 255, q.co[1] / 255, q.co[2] / 255, q.mt === 1 ? 1 : 0); }; for (let i = 1; i < q.p.length - 1; i++) { put(0); put(i); put(i + 1); } }
    return Object.assign({ mesh: { s0: out, soil: land(), rocks: rocks() } }, LEM);
  }
  const LEM = { base: [PIVOT - RISE + 0.6], fire: [0.7], bells: 0, r: 2, len: 9, aim: [PIVOT + 0.4], key: 'lem', size: 0.16 };
  // the landing place as a net of squares 8 m wide, bent like the Moon
  function land() {
    const v = [], D = 8, y = (x, z) => M0.ground(x, z) - (x * x + z * z) / 2 / M0.RM, P = (x, z) => [x, y(x, z), z], n = (x, z) => norm([y(x - 2, z) - y(x + 2, z), 4, y(x, z - 2) - y(x, z + 2)]);
    for (let x = -232; x < 1064; x += D) for (let z = -232; z < 232; z += D) for (const [a, b] of [[0, 0], [0, D], [D, D], [0, 0], [D, D], [D, 0]]) v.push(...P(x + a, z + b), ...n(x + a, z + b), 0, 0, 0, 0); return v;
  }
  function rocks() { // boulders: many where nobody should land, and a few small ones elsewhere, off the line of flight
    let sd = 5; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647, m = mesh();
    const one = (x, z, r) => { const c = [0.36, 0.35, 0.33, 0], y0 = M0.ground(x, z) - (x * x + z * z) / 2 / M0.RM + r * 0.25, N = 7, k = Array.from({ length: 4 }, () => Array.from({ length: N }, () => 0.75 + 0.45 * rnd())), P = (i, j) => { const a = -0.6 + i * 0.72, q = i === 3 ? 1 : k[i][j % N]; return [x + Math.cos(a) * Math.cos(j / N * TAU) * r * q, y0 + Math.sin(a) * r * 0.8 * q, z + Math.cos(a) * Math.sin(j / N * TAU) * r * q]; }; for (let i = 0; i < 3; i++) for (let j = 0; j < N; j++) { const a = P(i, j), b = P(i + 1, j), d = P(i + 1, j + 1), e = P(i, j + 1), w = norm(cross(add(b, a, -1), add(e, a, -1))); m.quad(a, b, d, e, w, c); } };
    for (const [a, b] of M0.ROCKS) for (let i = 0; i < 70; i++) one(a + rnd() * (b - a), (rnd() - 0.5) * 130, 0.6 + 2.6 * rnd() ** 3); for (let i = 0; i < 26; i++) { const q = rnd() * TAU, d = rnd() * 60; one(150 + Math.cos(q) * d, Math.sin(q) * d, 0.6 + 2 * rnd() ** 2); } for (let i = 0; i < 80; i++) one(-200 + rnd() * 1200, (rnd() < 0.5 ? -1 : 1) * (16 + 190 * rnd()), 0.25 + 0.7 * rnd() ** 3); return m.v;
  }
  function visitor() { const c = capsule(); delete c.mesh.chute; c.mesh.iss = station(); return c; }
  // What flies: its meshes and, for each stage, the flame's place and size and the height the camera looks at. Heights from the nozzle ends.
  // Our own rocket comes from the same model as in "Rockets": two stages, the satellite, and the two halves of the fairing.
  function ours(bare) { // bare: only the first stage, without its folded legs
    const core = window.RK3D.core(); if (!core.has('reusable')) core.add(window.RK3D.rockets); const out = { s0: [], s1: [], f1: [], f2: [] };
    for (const q of core.test.model('reusable').polys) {
      const n = q.n0, z = q.c[1] / 4; if (q.tag === 3 || [14, 15, 16, 23].includes(n) || (n === 17 && !q.cut) || (bare && n === 20)) continue;
      const to = n === 1 ? (q.c[0] > 0 ? out.f1 : out.f2) : z > 37 || n === 7 || n === 8 ? out.s1 : out.s0, k = q.p.length;
      const put = (i) => { const p = q.p[i], v = q.vn ? q.vn[i] : q.n; to.push(p[0] / 4, p[1] / 4 - PIVOT, p[2] / 4, v[0], v[1], v[2], q.co[0] / 255, q.co[1] / 255, q.co[2] / 255, q.mt === 1 ? 1 : 0); };
      for (let i = 1; i < k - 1; i++) { put(0); put(i); put(i + 1); }
    }
    return { mesh: out, base: [0, 33], fire: [2.1, 1], bells: 7, r: 2.2, len: 57, aim: [28, 46], key: 'ours' };
  }
  const satellite = (m, y, k, open) => { // folded inside the fairing, or with its panels out
    m.box(-1.1 * k, y, -1.1 * k, 1.1 * k, y + 3.4 * k, 1.1 * k, '#D9A441'); m.round(0, 0, [[y + 3.4 * k, 0.5 * k], [y + 4 * k, 1.1 * k], [y + 4.05 * k, 1.05 * k]], '#ECEAE3', 16); m.round(0, 0, [[y - 0.7 * k, 0.45 * k], [y, 0.2 * k]], '#7E8890', 14);
    for (const w of [-1, 1]) if (open) { m.box(Math.min(w * 1.1, w * 2.2) * k, y + 1.6 * k, -0.08, Math.max(w * 1.1, w * 2.2) * k, y + 1.8 * k, 0.08, '#A9B4BA'); for (let i = 0; i < 3; i++) { const a = w * (2.2 + i * 2.6) * k, b = w * (4.65 + i * 2.6) * k; m.box(Math.min(a, b), y + 0.6 * k, -0.06, Math.max(a, b), y + 2.8 * k, 0.06, '#27477E'); } } else m.box(w > 0 ? 1.12 * k : -1.3 * k, y + 0.4 * k, -k, w > 0 ? 1.3 * k : -1.12 * k, y + 3 * k, k, '#27477E');
  };
  const alone = () => { const m = mesh(); satellite(m, 23.4, 1, true); lower(m.v); return { mesh: { s0: m.v }, base: [22.7], fire: [0.22], bells: 0, r: 1, len: 5, aim: [25], key: 'sat' }; };
  // the space station, the same model as in "Rockets": its own axes are the way it flies, up, and right; its rear port at 0
  function station() {
    const core = window.RK3D.core(), out = []; if (!core.has('station')) core.add(window.RK3D.station); for (const q of core.test.model('station').polys) { if (q.tag === 0 && q.cut) continue; const put = (i) => { const p = q.p[i], v = q.vn ? q.vn[i] : q.n; out.push(p[0] / 1.9, p[1] / 1.9, p[2] / 1.9, v[0], v[1], v[2], q.co[0] / 255, q.co[1] / 255, q.co[2] / 255, q.mt === 1 ? 1 : 0); }; for (let i = 1; i < q.p.length - 1; i++) { put(0); put(i); put(i + 1); } }
    return out;
  }
  const lower = (v) => { for (let i = 1; i < v.length; i += 10) v[i] -= PIVOT; };
  // a rocket from the builder: its tanks as large as its fuel needs, as in the builder's drawing
  function built(R, look) {
    const { k, d, wide } = A.size(R), r = d / 2, f = wide / 2, sets = R.st.map(() => mesh()), base = [], aim = [], starts = []; let y = 1.4 * k; const DARK = '#22384A';
    R.st.forEach((s, i) => {
      const m = sets[i], len = s.vol / (Math.PI * r * r) * 1.06 + 0.4 * k, bell = (x, z, b, y1, h) => m.round(x, z, [[y1 - h, b], [y1 - h * 0.6, b * 0.85], [y1 - h * 0.2, b * 0.45], [y1, b * 0.35]], '#8D6D52', 12);
      if (i) { base.push(y - 1.6 * k); bell(0, 0, r * 0.55, y + 0.6 * k, 2.2 * k); } else { base.push(0); const n = s.n, ring = (c, q) => { const b = Math.min(r * 0.3, 0.8 * Math.PI * q / Math.max(c, 3)); for (let j = 0; j < c; j++) bell(q * Math.sin(j / c * TAU), q * Math.cos(j / c * TAU), b, 1.6 * k, 1.6 * k); }; if (n < 3) ring(n, n > 1 ? r * 0.5 : 0.001); else { const out = n < 9 ? n - 1 : Math.min(18, Math.round(n * 0.6)); ring(out, r * 0.76); if (n - out > 1) ring(Math.min(9, n - out), r * 0.4); else ring(1, 0.001); } }
      starts.push(y); m.round(0, 0, [[y, r * 0.98], [y + 2.6 * k, r]], DARK, 32); y += 2.6 * k; m.round(0, 0, [[y, r], [y + len, r]], look.body, 32); m.round(0, 0, [[y + len * 0.12, r * 1.004], [y + len * 0.12 + 0.9 * k, r * 1.004]], look.fuel[i ? 1 : 0], 32); m.round(0, 0, [[y + len, r], [y + len + 0.3 * k, r * 0.7], [y + len + 0.6 * k, 0]], look.body, 32); y += len;
      if (i < R.st.length - 1) { m.round(0, 0, [[y, r], [y + 2.8 * k, r]], DARK, 32); y += 2.8 * k; }
    });
    const last = sets[sets.length - 1]; last.round(0, 0, [[y, r], [y + 0.8 * k, r], [y + 0.8 * k, 0]], DARK, 32); y += 0.8 * k; satellite(last, y + 0.6 * f, f / 2.55 * 0.8, false);
    const nose = [[y, r], [y + f * 0.4, f], [y + f * 2.4, f], [y + f * 3.2, f * 0.82], [y + f * 3.8, f * 0.52], [y + f * 4.2, f * 0.22], [y + f * 4.4, 0]], out = {}; for (const [n, a] of [['f1', 0], ['f2', Math.PI]]) { const m = mesh(); m.round(0, 0, nose, '#F1EFE8', 16, a - Math.PI / 2, Math.PI); lower(m.v); out[n] = m.v; }
    const len = y + f * 4.4; sets.forEach((m, i) => { lower(m.v); out['s' + i] = m.v; aim.push((starts[i] + len) / 2 * (i ? 1 : 0.95)); });
    return { mesh: out, base, fire: R.st.map((s, i) => (i ? r * 0.5 : r * 0.95)), bells: Math.min(9, R.st[0].n), r, len, aim, key: look.key };
  }

  // ---------------- state
  const G = { S: null, ex: 'orbit', ship: null, go: false, run: false, arm: 0, sound: false, k: 0, speed: 1, pause: false, auto: false, yaw: 0.35, tip: 0.02, dist: 150, near: 1, aim: 28, keys: {}, touch: 0, map: null, path: [], smoke: [], q: 0, ms: 16, slow: 0, time: 0, frames: [], card: '', fit: 1, shift: 0, hand: false, ff: false, rate: {}, wait: 0, toast: 0 };
  const LEVELS = [[1.5, 16], [1.25, 14], [1, 12], [0.8, 10], [0.62, 8], [0.45, 7]]; // picture points per screen point, steps through the air
  let gl, P = {}, B = {}, tex = {}, el = {}, cv, last = 0;

  const buf = (a) => { const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(a), gl.STATIC_DRAW); return [b, a.length]; };
  // the pad and what flies, on the graphics chip
  function load() { const all = Object.assign({}, G.ship.mesh, ['sat', 'cap', 'back', 'lem'].includes(G.ship.key) ? {} : pad(G.ship.r, G.ship.len)); for (const k of ['pad', 'arms', 's0', 's1', 's2', 'f1', 'f2', 'ship', 'legs', 'chute', 'iss', 'soil', 'rocks']) { if (B[k]) gl.deleteBuffer(B[k][0]); B[k] = all[k] ? buf(all[k]) : null; } G.legs = -1; }
  function setup() {
    gl = cv.getContext('webgl', { antialias: true, alpha: false, powerPreference: 'high-performance' }); if (!gl) return false;
    const prog = (vs, fs, at) => { const p = gl.createProgram(); [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].forEach(([t, s]) => { const x = gl.createShader(t); gl.shaderSource(x, 'precision highp float;' + s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS) && !gl.isContextLost()) throw new Error(gl.getShaderInfoLog(x)); gl.attachShader(p, x); }); at.forEach((a, i) => gl.bindAttribLocation(p, i, a)); gl.linkProgram(p); const u = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { const k = gl.getActiveUniform(p, i).name; u[k] = gl.getUniformLocation(p, k); } return { p, u }; };
    P = { earth: prog(EV, EF, ['p']), solid: prog(MV, MF, ['p', 'n', 'c']), flame: prog(FV, FF, ['p']), puff: prog(PV, PF, ['p', 'c', 'u']) }; G.prog = prog;
    B = {}; load();
    B.full = buf([-1, -1, 3, -1, -1, 3]); const f = []; for (let i = 0; i < 24; i++) for (let j = 0; j < 14; j++) { const a = i / 24 * TAU, b = (i + 1) / 24 * TAU, y = j / 14, z = (j + 1) / 14; f.push(a, y, b, y, b, z, a, y, b, z, a, z); } B.flame = buf(f); B.puff = [gl.createBuffer(), 0];
    const T = (unit, img, N, rep) => { const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t); if (N) gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, N, N, 0, gl.RGBA, gl.UNSIGNED_BYTE, img); else gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
      if (rep) gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, rep ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); };
    G.tx = G.tx || { nz: noise(), map: earthMap() }; T(0, G.tx.nz, 256, true); T(1, G.tx.map, 0, true); if (G.S && G.S.world) lunar(); return true;
  }

  // The camera and all that is drawn, from the state between two steps. Everything here is double precision until the last subtraction.
  function scene(asp) { G.asp = asp;
    const S = G.S, o = S.old, k = o ? G.k : 1, x = o ? mix(o.x, S.x, k) : S.x, y = o ? mix(o.y, S.y, k) : S.y, ang = o ? mix(o.ang, S.ang, k) : S.ang, t = o ? mix(o.t, S.t, k) : S.t; // the clock stands still on the pad, and so must the Earth under it
    const r = Math.hypot(x, y), U = [x / r, y / r, 0], E = [U[1], -U[0], 0], Z = [0, 0, 1], nose = [Math.sin(ang), Math.cos(ang), 0];
    const up = rise(S), at = [x + U[0] * up, y + U[1] * up, 0], aim = add(add(add(at, S.world ? U : nose, G.aim - PIVOT + (G.lead || 0)), E, G.east || 0), U, -(G.sag || 0));
    const cp = Math.cos(G.tip), dir = add(add(add([0, 0, 0], Z, cp * Math.cos(G.yaw)), E, cp * Math.sin(G.yaw)), U, Math.sin(G.tip)); const far = (G.dist * G.near + (G.room || 0)) * G.fit; let eye = add(aim, dir, far);
    const low = Math.hypot(...eye) - orb(S) - (S.world ? Math.max(0, M0.ground(Math.atan2(eye[0], eye[1]) * M0.RM, eye[2])) : 0); if (low < 3) eye = add(eye, U, 3 - low);
    const F = norm(add(aim, eye, -1)), Rt = norm(cross(F, U)), Up = cross(Rt, F), tan = Math.tan(24 * Math.PI / 180) * Math.max(1, 0.8 / asp);
    return { S, t, at, aim, shift: G.shift, nose, ang, eye, F, Rt, Up, U, E, tan, asp, h: r - orb(S), H: Math.hypot(...eye) - orb(S), k };
  }
  // where the station's port is, as far above the capsule's own point as everything is drawn
  const port = (a) => { const q = B0.TR + PIVOT + MOUNT; return [Math.sin(a) * q + Math.cos(a) * B0.DOCK.face, Math.cos(a) * q - Math.sin(a) * B0.DOCK.face, 0]; };
  const rel = (p, C) => [p[0] - C.eye[0], p[1] - C.eye[1], p[2] - C.eye[2]];
  function matrix(C, n, f) { const s = 1 / C.tan, a = -(f + n) / (f - n), b = -2 * f * n / (f - n), X = C.Rt, Y = C.Up, W = C.F; const z = C.shift || 0; return [X[0] * s / C.asp, Y[0] * s + W[0] * z, -W[0] * a, W[0], X[1] * s / C.asp, Y[1] * s + W[1] * z, -W[1] * a, W[1], X[2] * s / C.asp, Y[2] * s + W[2] * z, -W[2] * a, W[2], 0, 0, b, 0]; }
  // where a place (metres from the camera) is on the screen, in points
  const spot = (q, C, w, h) => { const z = dot(q, C.F); return z > 0.1 ? [(dot(q, C.Rt) / (z * C.tan * C.asp) + 1) * w / 2, (1 - dot(q, C.Up) / (z * C.tan) - C.shift) * h / 2, z] : null; };
  const about = (a) => [Math.cos(a), -Math.sin(a), 0, Math.sin(a), Math.cos(a), 0, 0, 0, 1]; // columns: the rocket's own x, its nose, south
  // what only the Moon needs: made when somebody first goes there
  function lunar() {
    if (P.moon || !gl) return; P.moon = G.prog(EV, YF, ['p']); P.soil = G.prog(GV, GF, ['p', 'n']); P.shade = G.prog(SV, SF, ['p']); G.tx.moon = G.tx.moon || craters(); const t = gl.createTexture(), x = gl.getExtension('EXT_texture_filter_anisotropic');
    gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 512, 512, 0, gl.RGBA, gl.UNSIGNED_BYTE, G.tx.moon); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); if (x) gl.texParameterf(gl.TEXTURE_2D, x.TEXTURE_MAX_ANISOTROPY_EXT, 8);
  }
  // sunlight at a height, after the air: its colour, and none in the Earth's shadow
  function light(h, m) { h = Math.max(0, h / 1000); const t = (R + h) * Math.sqrt(Math.max(0, 1 - m * m)) - R, l = m > 0 ? 1 : clamp((t + 6) / 28, 0, 1), c = 1 / (Math.max(m, 0) + 0.025 * Math.exp(-11 * Math.max(m, 0))); return [0.0058, 0.0135, 0.0331].map((b) => l * 20 * Math.exp(-(b * 8 * Math.exp(-h / 8) + 0.0053 * Math.exp(-h / 1.2)) * c)); }

  function draw() {
    const [res, N] = LEVELS[G.q], dpr = Math.min(window.devicePixelRatio || 1, res), w = Math.max(1, Math.round(cv.clientWidth * dpr)), h = Math.max(1, Math.round(cv.clientHeight * dpr));
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } gl.viewport(0, 0, w, h);
    const C = scene(w / h), { S, eye } = C, re = Math.hypot(...eye), Lu = eye.map((v) => v / re), Le = norm([Lu[1], -Lu[0], 0]), Ls = cross(Le, Lu), toL = (v) => [dot(v, Le), dot(v, Lu), dot(v, Ls)];
    // the Earth and the sky
    const far = S.world ? P.moon : P.earth, W = S.world ? KM : R, RND = TAU * W, TL = S.world ? MTILES : TILES; let u = far.u; gl.useProgram(far.p); gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.depthMask(true);
    gl.uniform3fv(u.F, toL(add(C.F, C.Up, -C.tan * C.shift))); gl.uniform3fv(u.X, toL(C.Rt).map((v) => v * C.tan * C.asp)); gl.uniform3fv(u.Y, toL(C.Up).map((v) => v * C.tan)); gl.uniform1f(u.H, C.H / 1000); gl.uniform1f(u.N, N); gl.uniform3fv(u.S, toL(SUN));
    const a = mod(W * (Math.atan2(eye[0], eye[1]) - spin(S) * C.t) + RND / 2, RND) - RND / 2, b = W * Math.asin(eye[2] / re), tiles = (u) => TL.forEach((T, i) => gl.uniform2f(u['b' + i], mod(a, T), mod(b, T))); tiles(u);
    // the Earth's own axes: the axis stands in the plane of up and north at the pad, and the Earth turns about it
    const sl = Math.sin(A.LAT), cl = Math.cos(A.LAT), ax = [0, sl, -cl], th = A.OM * C.t - 80.6 * Math.PI / 180, q0 = [0, cl, sl], e0 = [1, 0, 0]; // q0 and e0: in the equator, under the pad and 90 degrees further east
    const X0 = add(q0.map((v) => v * Math.cos(th)), e0, -Math.sin(th)), Y0 = add(q0.map((v) => v * Math.sin(th)), e0, Math.cos(th));
    const cols = [Le, Lu, Ls]; if (S.world) { gl.uniform3fv(u.Ed, toL(EARTH)); gl.uniform1i(u.mn, 2); } else { gl.uniform2f(u.at, a, b); gl.uniform1i(u.map, 1); gl.uniformMatrix3fv(u.toE, false, cols.flatMap((c) => [dot(c, X0), dot(c, Y0), dot(c, ax)])); gl.uniformMatrix3fv(u.toW, false, cols.flat()); }
    gl.uniform1i(u.nz, 0); attr(B.full[0], [[2, 0]], 8); gl.drawArrays(gl.TRIANGLES, 0, 3);
    // the solid things, with their own depth
    gl.enable(gl.DEPTH_TEST); gl.clear(gl.DEPTH_BUFFER_BIT); const VP = matrix(C, Math.max(0.5, G.dist * 0.02), 40000), m = dot(C.U, SUN), sun = S.world ? [20, 19.6, 19] : light(C.h, m), day = clamp((m + 0.12) / 0.5, 0, 1), thin = S.world ? 0 : Math.exp(-C.h / 12000);
    if (B.soil) { const o = rel([0, M0.RM, 0], C); if (Math.hypot(...o) < 20000) { u = P.soil.u; gl.useProgram(P.soil.p); gl.uniformMatrix4fv(u.VP, false, VP); gl.uniform3fv(u.o, o); gl.uniform3fv(u.S, toL(SUN)); gl.uniform1f(u.H, C.H / 1000); gl.uniform1i(u.mn, 2); gl.uniformMatrix3fv(u.toW, false, cols.flat()); tiles(u); attr(B.soil[0], [[3, 0], [3, 12]], 40); gl.drawArrays(gl.TRIANGLES, 0, B.soil[1] / 10); if (S.feet < 260 && S.part !== 'orbit') shadow(C, VP); } }
    G.sun = sun; const base = add(C.at, C.nose, G.ship.base[S.k] - PIVOT);
    u = P.solid.u; gl.useProgram(P.solid.p); gl.uniformMatrix4fv(u.VP, false, VP); gl.uniform3fv(u.S, SUN); gl.uniform3fv(u.sun, sun); gl.uniform3fv(u.sky, S.world ? [0.5, 0.5, 0.52] : [0.9 * thin + 0.05, 1.5 * thin + 0.06, 2.6 * thin + 0.08].map((v) => v * day * 1.3 + 0.10 + 0.5 * (1 - day))); gl.uniform3fv(u.low, S.world ? [1.5, 1.47, 1.4] : [1.1, 1.2, 1.3].map((v) => v * day * 0.9 + 0.06 + 0.22 * (1 - day)));
    gl.uniform3f(u.glow, 9, 5, 2); gl.uniform4f(u.fire, ...rel(add(base, C.nose, -8), C), S.thr && !S.k && !['sat', 'cap', 'lem'].includes(G.ship.key) ? 1 : 0);
    const solid = (k, M, o) => { if (!B[k]) return; gl.uniformMatrix3fv(u.M, false, M); gl.uniform3fv(u.o, o); attr(B[k][0], [[3, 0], [3, 12], [4, 24]], 40); gl.drawArrays(gl.TRIANGLES, 0, B[k][1] / 10); };
    const pa = A.OMP * C.t, pp = [Math.sin(pa) * RE, Math.cos(pa) * RE, 0], dp = Math.hypot(...rel(pp, C)); if (dp < 30000) { solid('pad', about(pa), rel(pp, C)); const c = Math.cos(pa), q = Math.sin(pa), d = G.arm * 9; solid('arms', about(pa), rel([pp[0] - c * d, pp[1] + q * d, 0], C)); }
    if (B.rocks) { const o = rel([0, M0.RM, 0], C); if (Math.hypot(...o) < 9000) solid('rocks', about(0), o); }
    if (B.ship) { const a = S.site + A.OMP * C.t, o = rel([Math.sin(a) * RE, Math.cos(a) * RE, 0], C); if (Math.hypot(...o) < 30000) solid('ship', about(a), o); if (G.legs !== S.legs) { G.legs = S.legs; if (B.legs) gl.deleteBuffer(B.legs[0]); B.legs = buf(legs(S.legs)); } solid('legs', about(C.ang), rel(C.at, C)); }
    if (B.iss) { const a = B0.berth(S, C.t), o = rel(port(a), C); if (Math.hypot(...o) < 30000) solid('iss', about(a), o); }
    if (S.open && B.chute) { const q = Math.sqrt((S.wide || 1) / B0.CAP.chute); solid('chute', about(C.ang).map((v, i) => v * (i > 2 && i < 6 ? 0.55 + 0.45 * q : Math.max(0.04, q))), rel(C.at, C)); }
    const M = about(C.ang), or = rel(C.at, C); for (let i = S.k; i < S.n; i++) solid('s' + i, M, or); if (S.fair) { solid('f1', M, or); solid('f2', M, or); }
    for (const d of S.drops) { const p = S.old && S.old.d.find((e) => e[0] === d), K = p ? C.k : 1, dx = p ? mix(p[1], d.x, K) : d.x, dy = p ? mix(p[2], d.y, K) : d.y, da = p ? mix(p[3], d.ang, K) : d.ang, r = Math.hypot(dx, dy), o = rel([dx + dx / r * (PIVOT + MOUNT), dy + dy / r * (PIVOT + MOUNT), 0], C); if (Math.hypot(...o) < 30000) solid(d.kind === 'booster' ? 's' + d.k : d.side > 0 ? 'f1' : 'f2', about(da), o); }
    // smoke, then fire
    gl.depthMask(false); gl.enable(gl.BLEND); puffs(C, VP);
    const glow = S.hot ? clamp((S.hot - 25000) / 180000, 0, 1) : 0;
    const jet = S.part === 'near' && S.fire && (S.fire[0] || S.fire[1]); if (S.thr > 0 || glow || jet) {
      u = P.flame.u; gl.useProgram(P.flame.p); gl.blendFunc(gl.ONE, gl.ONE); gl.uniformMatrix4fv(u.VP, false, VP); gl.uniformMatrix3fv(u.M, false, M); gl.uniform3fv(u.o, or); gl.uniform1f(u.time, G.still ? 0 : G.time % 100); attr(B.flame[0], [[2, 0]], 8);
      const p = S.world ? 0 : A.air(C.h).p / P0, one = (x, z, r, len, wide, y, co, pw) => { gl.uniform3f(u.sz, r, len, wide); gl.uniform2f(u.xy, x, z); gl.uniform1f(u.y0, y - PIVOT); gl.uniform3fv(u.co, co); gl.uniform1f(u.pw, pw); gl.drawArrays(gl.TRIANGLES, 0, B.flame[1] / 2); }, v = 1 - p;
      const f = G.ship.fire[S.k], y = G.ship.base[S.k], z = f / 2.1, n = G.ship.bells;
      if (glow) { gl.uniformMatrix3fv(u.M, false, about(C.ang + Math.PI)); const y0 = 2 * PIVOT - y, w = G.ship.r * 1.12; one(0, 0, w, w * 7, 1.5, y0 + 0.5, [1, 0.36, 0.12], glow * 0.6); one(0, 0, w * 0.9, w * 2.2, 1.1, y0 + 0.4, [1, 0.62, 0.4], glow * 0.45); gl.uniformMatrix3fv(u.M, false, M); } // the hot air in front of the base streams past
      if (jet) for (const [on, turn, y0] of [[S.fire[0] > 0, C.ang, 19], [S.fire[0] < 0, C.ang + Math.PI, 23.4], [S.fire[1] > 0, C.ang - Math.PI / 2, 23.2], [S.fire[1] < 0, C.ang + Math.PI / 2, 23.2]]) if (on) { gl.uniformMatrix3fv(u.M, false, about(turn)); for (const e of [-1.1, 1.1]) one(0, e, 0.12, 3, 3.5, y0, [0.55, 0.62, 0.9], 0.7); gl.uniformMatrix3fv(u.M, false, M); }
      if (!S.thr); else if (G.ship.key === 'lem') { one(0, 0, f, 4 + 9 * S.thr, 3.2, y, [0.5, 0.42, 0.42], 0.16 + 0.5 * S.thr); one(0, 0, f * 0.8, 1.6 + 2 * S.thr, 1.3, y, [1, 0.62, 0.4], 0.35 + 0.4 * S.thr); } else if (['sat', 'cap'].includes(G.ship.key)) one(0, 0, f, 5, 3, y, [0.45, 0.5, 0.8], 0.6);
      else if (!S.k) { one(0, 0, f, (38 + 60 * v * v) * z, 1.15 + 7 * v ** 6, y, [1, 0.42, 0.10], S.thr * (0.9 - 0.45 * v ** 4)); for (let i = 0; i < n; i++) { const a = i / Math.max(1, n - 1) * TAU, e = i < n - 1 ? f * 0.68 : 0; one(e * Math.sin(a), e * Math.cos(a), f * 0.24, (9 + 6 * v) * z, 1.2 + v, y, [1, 0.6, 0.25], S.thr * 0.7); } }
      else { one(0, 0, f, 34 * f, 7, y, [0.35, 0.42, 0.75], 0.32); one(0, 0, f * 0.95, 9 * f, 2.2, y, [1, 0.6, 0.3], 0.8); }
    }
    gl.depthMask(true); gl.disable(gl.BLEND); if (el.hud) hud(C);
  }
  function shadow(C, VP) { // on the ground below, as it lies there
    const x = Math.atan2(C.at[0], C.at[1]) * M0.RM, s = Math.min(1.2, Math.max(0, C.h) / Math.max(1, dot(SUN, C.U)) / 100), g = M0.ground(x), u = P.shade.u; gl.useProgram(P.shade.p); gl.uniformMatrix4fv(u.VP, false, VP); gl.uniformMatrix3fv(u.M, false, about(C.ang)); gl.uniform3fv(u.o, rel(C.at, C)); gl.uniform3fv(u.S, SUN); gl.uniform3fv(u.U, C.U); gl.uniform3fv(u.g, rel([C.U[0] * (M0.RM + g + 0.12), C.U[1] * (M0.RM + g + 0.12), 0], C)); gl.uniform3f(u.co, 0.075, 0.075, 0.08);
    attr(B.s0[0], [[3, 0]], 40); gl.drawArrays(gl.TRIANGLES, 0, B.s0[1] / 10);
  }
  function attr(b, list, stride) { gl.bindBuffer(gl.ARRAY_BUFFER, b); for (let i = 0; i < 3; i++) if (list[i]) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, list[i][0], gl.FLOAT, false, stride, list[i][1]); } else gl.disableVertexAttribArray(i); }
  // smoke hangs in the air where it was left; a: angle round the turning Earth, r: height
  function puffs(C, VP) {
    const out = []; for (const s of G.smoke) { const a = s.a + spin(C.S) * C.t, r = orb(C.S) + s.r, d = rel([Math.sin(a) * r, Math.cos(a) * r, s.z], C); out.push([dot(d, C.F), d, s]); } if (!out.length) return; out.sort((a, b) => b[0] - a[0]);
    const v = [], L = G.sun.map((c) => 1 - Math.exp(-(c * 0.085 + 0.22))); for (const [z, d, s] of out) { if (z < 2) continue; const f = s.t / s.life, sz = s.s * (1 + s.g * Math.sqrt(f)), al = s.o * (1 - f) * clamp(z / sz - 0.3, 0, 1); const P4 = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([x, y]) => [...add(add(d, C.Rt, x * sz), C.Up, y * sz), Math.pow(L[0], 0.45), Math.pow(L[1], 0.45), Math.pow(L[2], 0.45), al, x, y]); v.push(...P4[0], ...P4[1], ...P4[2], ...P4[0], ...P4[2], ...P4[3]); }
    gl.useProgram(P.puff.p); gl.uniformMatrix4fv(P.puff.u.VP, false, VP); gl.uniform1i(P.puff.u.nz, 0); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.bindBuffer(gl.ARRAY_BUFFER, B.puff[0]); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STREAM_DRAW); attr(B.puff[0], [[3, 0], [4, 12], [2, 28]], 36); if (C.S.world) gl.disable(gl.DEPTH_TEST); gl.drawArrays(gl.TRIANGLES, 0, v.length / 9); gl.enable(gl.DEPTH_TEST);
  }
  function smoke(dt) { // dt in flight seconds
    const S = G.S, L = A.look(S), r = Math.random, a = L.up - spin(S) * S.t; for (const s of G.smoke) { s.t += dt; s.a += s.vx * dt / orb(S); s.z += s.vz * dt; s.r += s.vr * dt; const q = Math.exp(-dt * 0.9); s.vx *= q; s.vz *= q; } G.smoke = G.smoke.filter((s) => s.t < s.life);
    if (S.world) { // dust that the engine blows away flat over the ground: without air it does not billow
      const f = S.part === 'hand' && S.thr > 0 && S.feet < 38 ? (1 - S.feet / 38) : 0; G.puff = Math.min(8, (G.puff || 0) + dt * 60 * f); while (G.puff > 1) { G.puff--; if (G.smoke.length > 240) continue; const q = r() * TAU, v = 16 + 16 * r(), x = M0.along(S) + Math.cos(q) * 3; G.smoke.push({ a: x / M0.RM, r: M0.ground(x) + 0.3 + 0.5 * r(), z: Math.sin(q) * 3, vx: Math.cos(q) * v, vz: Math.sin(q) * v, vr: 0.6 + 0.8 * r(), t: 0, life: 1.6 + r(), s: 1.2, g: 3, o: 0.1 + 0.16 * f }); } return;
    }
    if (S.phase === 'pad' && G.ship.key !== 'sat') { G.puff = Math.min(6, (G.puff || 0) + dt * 5); while (G.puff > 1) { G.puff--; G.smoke.push({ a: (G.ship.r + 0.5) / RE, r: MOUNT + G.ship.len * (r() < 0.5 ? 0.3 : 0.62), z: 0, vx: 4 + 3 * r(), vz: 2 * (r() - 0.5), vr: -0.8, t: 0, life: 4, s: 0.9, g: 3, o: 0.32 }); } } // cold oxygen boiling off
    if (S.k || S.phase === 'push' || S.thr < 0.15 || L.h > 14000) return; G.puff = Math.min(6, (G.puff || 0) + dt * (L.h < 250 ? 26 : 7));
    while (G.puff > 1) { G.puff--; if (G.smoke.length > 200) continue; const q = r() * TAU, v = 14 + 22 * r(); if (L.h < 250) G.smoke.push({ a: a + (r() - 0.5) * 8 / RE, r: 3 + 5 * r(), z: (r() - 0.5) * 8, vx: Math.cos(q) * v, vz: Math.sin(q) * v, vr: 1.5 + 2 * r(), t: 0, life: 9 + 7 * r(), s: 6, g: 3.2, o: 0.55 }); else G.smoke.push({ a: a - 45 * Math.sin(L.tilt) / RE, r: L.h - 45 * Math.cos(L.tilt), z: 0, vx: (r() - 0.5) * 6, vz: (r() - 0.5) * 6, vr: 0, t: 0, life: 9, s: 5, g: 2.4, o: 0.28 }); }
  }

  // ---------------- instruments
  const pen = (c) => { const r = Math.min(2, window.devicePixelRatio || 1), w = c.clientWidth, h = c.clientHeight, W = Math.round(w * r), H = Math.round(h * r); if (c.width !== W || c.height !== H) { c.width = W; c.height = H; } const g = c.getContext('2d'); g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, w, h); return [g, w, h]; };
  const OR = '#F08A3C', GREEN = '#7ADA8E', INK = '#F3F0E8', SOFT = '#B9C4D0';
  const back = () => G.ex === 'home' || G.ex === 'land', docking = () => G.ex === 'dock', near2 = () => docking() && G.S.part === 'near', moon = () => G.ex === 'moon', low2 = () => moon() && G.S.part === 'hand', four = () => near2() || low2(), by = () => (moon() ? M0 : back() || docking() ? B0 : A);
  const aimed = (S, L) => (G.ex === 'higher' ? L.path : by().mark(S, L));
  // does this exercise ask for steering at this moment?
  const steered = (S) => (moon() ? S.part === 'hand' : docking() ? S.part === 'near' : steers(S)), steers = (S) => !['lift', 'higher'].includes(G.ex) && !(G.ex === 'land' && S.help) && !(G.ex === 'home' && S.open);
  // Round the craft: a ring in the plane of flight. The orange line is the nose, the green gate where it should point, the small circle the way it flies.
  function hud(C) {
    const [g, w, h] = pen(el.hud), S = G.S; if (!G.go || G.over || S.phase === 'pad' || S.phase === 'end') return; if (docking()) return lane(g, w, h, C); if (moon()) return places(g, w, h, C); const L = A.look(S), c = rel(C.aim, C), m = spot(c, C, w, h); if (!m) return;
    if (B.ship && L.h < 9000 && L.h > 60) { const a = S.site + A.OMP * C.t, q = spot(rel([Math.sin(a) * (RE + MOUNT), Math.cos(a) * (RE + MOUNT), 0], C), C, w, h); if (q) { const r = Math.max(14, 52 * h / 2 / (q[2] * C.tan)); g.strokeStyle = GREEN; g.lineWidth = 2; for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(q[0], q[1], r, i * TAU / 4 + 0.35, (i + 1) * TAU / 4 - 0.35); g.stroke(); } g.font = '700 13px Inter,sans-serif'; g.fillStyle = GREEN; g.textAlign = 'left'; g.fillText(t('Ship'), q[0] + r + 7, q[1] + 4); } }
    if (!steered(S) || S.phase === 'coast' || (S.seen && !back())) return;
    const r = Math.min(G.gap * 0.43, w * 0.41) * m[2] * C.tan * 2 / h, at = (a, k) => spot(add(add(c, C.U, Math.cos(a) * r * k), C.E, Math.sin(a) * r * k), C, w, h);
    const line = (from, to, k, co, wd) => { g.beginPath(); for (let i = 0; i <= 24; i++) { const q = at(from + (to - from) * i / 24, k); if (!q) return; if (i) g.lineTo(q[0], q[1]); else g.moveTo(q[0], q[1]); } g.strokeStyle = co; g.lineWidth = wd; g.stroke(); };
    g.lineCap = 'round'; for (let i = 0; i < 4; i++) line(i * TAU / 4, (i + 1) * TAU / 4, 1, 'rgba(243,240,232,.20)', 1.5);
    const path = S.phase === 'up' ? L.wind : L.path, p = at(path, 1); if (p && L.V > 20) { g.beginPath(); g.arc(p[0], p[1], 5, 0, TAU); g.strokeStyle = INK; g.lineWidth = 2; g.stroke(); }
    if (S.help) { const a = aimed(S, L), off = A.wrap(a - L.tilt), good = Math.abs(off) < 0.05; for (const e of [-0.075, 0.075]) { const u = at(a + e, 0.94), v = at(a + e, 1.075); if (u && v) { g.beginPath(); g.moveTo(u[0], u[1]); g.lineTo(v[0], v[1]); g.strokeStyle = GREEN; g.lineWidth = good ? 5 : 3.5; g.stroke(); } } line(a - 0.075, a + 0.075, 1.075, GREEN, good ? 5 : 3.5); if (!good) { const k = Math.sign(off); if (Math.abs(off) > 0.12) line(L.tilt, a - k * 0.1, 1.0, 'rgba(122,218,142,.55)', 3); const u = at(a - k * 0.09, 1), v1 = at(a - k * 0.15, 1.045), v2 = at(a - k * 0.15, 0.955); if (u && v1 && v2) { g.beginPath(); g.moveTo(u[0], u[1]); g.lineTo(v1[0], v1[1]); g.lineTo(v2[0], v2[1]); g.fillStyle = GREEN; g.fill(); } } }
    const n0 = at(L.tilt, 0.9), n1 = at(L.tilt, 1.07); if (n0 && n1) { g.beginPath(); g.moveTo(n0[0], n0[1]); g.lineTo(n1[0], n1[1]); g.strokeStyle = '#0A1322'; g.lineWidth = 8; g.stroke(); g.strokeStyle = OR; g.lineWidth = 5; g.stroke(); }
  }
  // to the station: a mark that shows where it is, and on the last metres the line to its port
  function lane(g, w, h, C) {
    const S = G.S, a = B0.berth(S, C.t), P0_ = port(a), E = [Math.cos(a), -Math.sin(a), 0], U = [Math.sin(a), Math.cos(a), 0], see = (x, y) => spot(rel(add(add(P0_, E, x), U, y), C), C, w, h), q = see(0, 0); g.font = '700 13px Inter,sans-serif'; g.lineCap = 'round';
    if (S.part === 'meet') { if (!q || q[0] < 0 || q[0] > w || q[1] < 0 || q[1] > h) return; g.strokeStyle = GREEN; g.lineWidth = 2; g.strokeRect(q[0] - 11, q[1] - 11, 22, 22); g.fillStyle = GREEN; g.textAlign = q[0] > w * 0.7 ? 'right' : 'left'; g.fillText(t('Space station'), q[0] + (q[0] > w * 0.7 ? -18 : 18), q[1] + 4); return; }
    const x = S.rel.x, good = Math.abs(S.rel.y) < B0.DOCK.wide; g.strokeStyle = GREEN; g.fillStyle = GREEN; for (let d = -4; d > Math.max(-150, x - 6); d -= 8) { const a1 = see(d, 0), b1 = see(d - 3.5, 0); if (a1 && b1 && a1[2] > 2 && b1[2] > 2) { g.globalAlpha = d < x ? 0.3 : 0.9; g.beginPath(); g.moveTo(a1[0], a1[1]); g.lineTo(b1[0], b1[1]); g.lineWidth = good ? 4 : 2.5; g.stroke(); } } g.globalAlpha = 1;
    const ring = [], N = 24; for (let i = 0; i <= N; i++) { const e = i / N * TAU, p = spot(rel(add(add(add(P0_, E, -0.1), U, Math.sin(e) * 1.25), [0, 0, 1], Math.cos(e) * 1.25), C), C, w, h); if (p) ring.push(p); } if (ring.length > N) { g.beginPath(); for (const p of ring) g.lineTo(p[0], p[1]); g.lineWidth = 3; g.stroke(); }
    if (!good) { const m = see(x, S.rel.y), n = see(x, 0); if (m && n) { const k = Math.sign(n[1] - m[1]), y1 = n[1] - k * 7; if (Math.abs(n[1] - m[1]) > 16) { g.setLineDash([3, 6]); g.lineWidth = 2; g.beginPath(); g.moveTo(m[0], m[1]); g.lineTo(n[0], y1); g.stroke(); g.setLineDash([]); g.beginPath(); g.moveTo(n[0], y1); g.lineTo(n[0] - 6, y1 - k * 9); g.lineTo(n[0] + 6, y1 - k * 9); g.fill(); } } }
  }
  // above the Moon: green ground where the lander can stand, and a ring where it would come down now
  function places(g, w, h, C) {
    const S = G.S; if (S.part !== 'hand') { G.ring = null; return; } const x0 = Math.atan2(C.at[0], C.at[1]) * M0.RM, on = (x, z) => { const r = M0.RM + M0.ground(x, z) + 0.15, a = x / M0.RM; return spot(rel([Math.sin(a) * r, Math.cos(a) * r, z], C), C, w, h); };
    const shape = (pts) => { if (pts.some((p) => !p)) return false; g.beginPath(); for (const p of pts) g.lineTo(p[0], p[1]); g.closePath(); return true; }; g.lineJoin = 'round';
    for (const [a, b] of M0.FREE) { const from = Math.max(a, x0 - 140), to = Math.min(b, x0 + 420); if (to - from < 4) continue; const p = [], q = [], N = Math.ceil((to - from) / 10); for (let i = 0; i <= N; i++) { const x = from + (to - from) * i / N, u = on(x, 7), v = on(x, -7); if (u && v) { p.push(u); q.unshift(v); } } if (p.length > 1 && shape(p.concat(q))) { g.fillStyle = 'rgba(122,218,142,.20)'; g.fill(); g.strokeStyle = GREEN; g.lineWidth = 1.6; g.stroke(); } }
    const e = M0.guess(S); if (!e) { G.ring = null; return; } G.ring = G.ring == null ? e[0] : mix(G.ring, e[0], 0.12); const r = G.ring, ok = M0.clear(r), co = ok ? GREEN : '#FF7B6B', ring = Array.from({ length: 28 }, (_, i) => on(r + Math.cos(i / 28 * TAU) * 5.5, Math.sin(i / 28 * TAU) * 5.5)); if (!shape(ring)) return; g.strokeStyle = co; g.lineWidth = 3.5; g.stroke();
    if (S.feet > 12) { const c = spot(rel(C.at, C), C, w, h), m = on(r, 0); if (c && m) { g.setLineDash([3, 7]); g.lineWidth = 2; g.beginPath(); const d = Math.hypot(m[0] - c[0], m[1] - c[1]) || 1, k = Math.min(0.9, 4.5 * h / 2 / (c[2] * C.tan) / d); g.moveTo(mix(c[0], m[0], k), mix(c[1], m[1], k)); g.lineTo(m[0], m[1]); g.stroke(); g.setLineDash([]); } }
  }
  // the map above the Moon: the whole way down, and then the ground from the side
  function descent(g, w, h, L) {
    const S = G.S, hand = S.part === 'hand', x = M0.along(S); g.font = '600 11px Inter,sans-serif'; g.lineJoin = 'round'; const line = (pts, co, wd, dash) => { g.beginPath(); for (const p of pts) g.lineTo(...p); g.setLineDash(dash || []); g.strokeStyle = co; g.lineWidth = wd; g.stroke(); g.setLineDash([]); }, dot2 = (a, b, r, co) => { g.beginPath(); g.arc(a, b, r, 0, TAU); g.fillStyle = co; g.fill(); };
    if (hand) { const X0 = Math.min(-60, x - 40), X1 = Math.max(720, x + 80), sx = (v) => 6 + (v - X0) / (X1 - X0) * (w - 12), sy = (v) => h - 26 - v / 190 * (h - 38), p = [[0, h]]; for (let i = 0; i <= 90; i++) { const v = X0 + (X1 - X0) * i / 90; p.push([sx(v), sy(M0.ground(v))]); } p.push([w, h]); g.beginPath(); for (const q of p) g.lineTo(...q); g.fillStyle = '#5E6163'; g.fill(); g.fillStyle = '#3B3D3F'; for (const [a, b] of M0.ROCKS) for (let v = a; v < b; v += 16) { g.beginPath(); g.arc(sx(v), sy(M0.ground(v)), 2.4, 0, TAU); g.fill(); }
      for (const [a, b] of M0.FREE) { const f = Math.max(a, X0), t2 = Math.min(b, X1); if (t2 > f) line([[sx(f), sy(M0.ground(f)) + 1], [sx(t2), sy(M0.ground(t2)) + 1]], GREEN, 4); } if (G.ring != null) line([[sx(x), sy(L.h)], [sx(G.ring), sy(M0.ground(G.ring))]], INK, 1.3, [3, 4]); dot2(sx(x), sy(L.h), 4, OR); g.fillStyle = SOFT; g.textAlign = 'left'; g.fillText(t('Green: smooth ground'), 8, h - 7, w - 12); return; }
    const X0 = -M0.RUN / 1000 - 40, sx = (v) => 8 + (v - X0) / (18 - X0) * (w - 16), sy = (v) => h - 24 - v / 19 * (h - 40); g.fillStyle = '#5E6163'; g.fillRect(0, sy(0), w, h); line(G.path.concat([[x / 1000, L.h / 1000]]).map(([a, b]) => [sx(a), sy(b)]), OR, 2); line([[sx(0), sy(0)], [sx(0), sy(2.6)]], GREEN, 2); g.fillStyle = GREEN; g.textAlign = 'right'; g.fillText(t('Landing place'), w - 8, sy(3.4)); dot2(sx(x / 1000), sy(L.h / 1000), 4, OR); g.fillStyle = INK; g.textAlign = 'left'; g.fillText(tf('{n} km to go', { n: nf(Math.max(0, -x / 1000)) }), 8, h - 7);
  }
  // the map to the station, which stands still in the middle: height against distance. Dotted: where a push now would lead.
  function approach(g, w, h, L) {
    const S = G.S; g.font = '600 11px Inter,sans-serif'; g.lineJoin = 'round'; const line = (pts, co, wd, dash) => { g.beginPath(); for (const p of pts) g.lineTo(...p); g.setLineDash(dash || []); g.strokeStyle = co; g.lineWidth = wd; g.stroke(); g.setLineDash([]); }, dot2 = (x, y, r, co) => { g.beginPath(); g.arc(x, y, r, 0, TAU); g.fillStyle = co; g.fill(); };
    if (S.part === 'near') { const sx = (x) => w * 0.76 + x * (w * 0.72 / 155), sy = (y) => h * 0.5 - y * (w * 0.72 / 155) * 2, q = S.rel; g.fillStyle = 'rgba(122,218,142,.14)'; g.beginPath(); g.moveTo(sx(0), sy(0.6)); g.lineTo(sx(-155), sy(9)); g.lineTo(sx(-155), sy(-9)); g.lineTo(sx(0), sy(-0.6)); g.fill(); line([[sx(-155), sy(0)], [sx(0), sy(0)]], GREEN, 1, [4, 4]); g.fillStyle = '#E7E4DA'; g.fillRect(sx(0), sy(0) - 4, w * 0.2, 8); g.fillStyle = '#C58A3A'; g.fillRect(sx(0) + w * 0.1, sy(0) - 12, w * 0.13, 3);
      const p = []; for (let i = 0; i <= 20; i++) { const e = S.help ? { x: q.x + q.vx * i * 4, y: q.y + q.vy * i * 0.2 } : B0.drift(q, i * 4); if (e.x > 0) break; p.push([sx(e.x), sy(e.y)]); } line(p, INK, 1.3, [2, 4]); dot2(sx(q.x), sy(q.y), 4, OR); g.fillStyle = SOFT; g.textAlign = 'left'; g.fillText(nf(Math.max(0, -q.x), -q.x < 10 ? 1 : 0) + ' m', 8, h - 8); return; }
    const X0 = Math.min(-135, G.path[0][0] - 8), X1 = 45, sx = (x) => 8 + (x - X0) / (X1 - X0) * (w - 16), sy = (y) => h - 24 - (y - 376) / 28 * (h - 40); line([[0, sy(400)], [w, sy(400)]], 'rgba(185,196,208,.45)', 1, [4, 4]); g.fillStyle = SOFT; g.textAlign = 'left'; g.fillText('400 km', 8, sy(400) - 5);
    const p = B0.guess(S), z = p[p.length - 1], hit = z && Math.abs(z[0]) < 3; if (z) { line(p.map(([x, y]) => [sx(x), sy(y)]), hit ? GREEN : INK, hit ? 2.2 : 1.3, [3, 4]); if (!hit) dot2(sx(z[0]), sy(z[1]), 2.5, INK); } line(G.path.map(([x, y]) => [sx(x), sy(y)]), OR, 2);
    g.strokeStyle = GREEN; g.lineWidth = 2; g.strokeRect(sx(0) - 6, sy(400) - 6, 12, 12); dot2(sx(-B0.gap(S, L) / 1000), sy(L.h / 1000), 4, OR); g.fillStyle = INK; g.textAlign = 'center'; g.fillText(S.pushes ? t('Dotted: your way up') : t('Dotted: if you push now'), w / 2, h - 7, w - 8);
  }
  // the way back, height against distance: the path so far, where it would come down without its engines, and the ship
  function chart(g, w, h, L) {
    const S = G.S, land = G.ex === 'land', x0 = G.path[0][0], x1 = land ? S.site * R - G.org * R : 0, here = G.path.length ? way(L) : 0, near = land && L.h < 7000, X0 = near ? x1 - 2.5 : x0 - 5, X1 = near ? x1 + 2.5 : land ? x1 + 40 : Math.max(x0 + 1500, here + 400), Y = near ? 7 : land ? 84 : 145; g.font = '600 11px Inter,sans-serif'; g.lineJoin = 'round';
    const sx = (x) => 8 + (x - X0) / (X1 - X0) * (w - 16), sy = (y) => h - 16 - y / Y * (h - 28); g.fillStyle = 'rgba(70,110,150,.35)'; g.fillRect(0, sy(land ? 60 : 100), w, h); g.fillStyle = '#1F4A72'; g.fillRect(0, sy(0), w, h);
    const line = (pts, co, dash) => { g.beginPath(); for (const p of pts) g.lineTo(sx(p[0]), sy(p[1])); g.setLineDash(dash || []); g.strokeStyle = co; g.lineWidth = dash ? 1.3 : 2; g.stroke(); g.setLineDash([]); };
    line(G.path.concat([[here, L.h / 1000]]), OR); if (land) { if (L.h > 300 && S.phase !== 'end') { const p = []; B0.ahead(S, p); line(p.map(([a, y]) => [(a - G.org) * R, y / 1000]), INK, [3, 4]); } g.fillStyle = GREEN; const a = sx(x1), b = sy(0); g.fillRect(a - 9, b - 3, 18, 5); g.textAlign = near ? 'left' : 'right'; g.fillText(t('Ship'), near ? a + 13 : a - 13, b - 4); }
    else { g.fillStyle = SOFT; g.textAlign = 'right'; g.fillText('100 km', w - 8, sy(100) - 5); } g.beginPath(); g.arc(sx(here), sy(Math.max(0, L.h / 1000)), 4, 0, TAU); g.fillStyle = OR; g.fill();
  }
  const way = (L) => R * A.wrap(L.up - A.OMP * G.S.t - G.org); // how far round the turning Earth from where the map begins, km
  const km = (m) => nf(m / 1000, Math.abs(m) < 9950 ? 1 : 0);
  function map(L) {
    if (!el.map.clientWidth) return; const [g, w, h] = pen(el.map), S = G.S; if (moon()) return descent(g, w, h, L); if (docking()) return approach(g, w, h, L); if (G.ex === 'land' || (G.ex === 'home' && G.low)) return chart(g, w, h, L); const whole = G.map === null ? !!S.seen || (S.phase === 'push' && L.peri > 0) : G.map; g.font = '600 11px Inter,sans-serif'; g.lineJoin = 'round';
    if (whole) { // the Earth and the orbit from the side, to scale
      const big = G.ex === 'higher' ? 8 : 1, swell = (r) => (big > 1 ? R + Math.max(0, r - R) * big : r); // between 200 and 400 km there is little to see, so there heights are drawn 8 times as large
      const far = Math.max(R + 700, isFinite(L.apo) ? swell(Math.min(L.apo / 1000, 60000) + R) : 3 * R, big > 1 ? R + 440 * big : 0), k = Math.min(w, h - 26) / 2 * 0.93 / far, cx = w / 2, cy = (h - 24) / 2 + 2, sc = (x, y) => { const q = Math.hypot(x, y) / 1000, z = swell(q) / q; return [cx + x / 1000 * z * k, cy - y / 1000 * z * k]; };
      g.beginPath(); g.arc(cx, cy, R * k, 0, TAU); g.fillStyle = '#2F5F8F'; g.fill(); const rr = R * k, nx = -SUN[0] * rr, ny = SUN[1] * rr, dusk = g.createLinearGradient(cx - nx, cy - ny, cx + nx, cy + ny); dusk.addColorStop(0.35, 'rgba(5,10,20,0)'); dusk.addColorStop(0.75, 'rgba(5,10,20,.72)'); g.beginPath(); g.arc(cx, cy, rr, 0, TAU); g.fillStyle = dusk; g.fill();
      if (big > 1) { g.beginPath(); g.arc(cx, cy, (R + 400 * big) * k, 0, TAU); g.setLineDash([4, 5]); g.strokeStyle = SOFT; g.lineWidth = 1; g.stroke(); g.setLineDash([]); g.fillStyle = SOFT; g.textAlign = 'center'; g.fillText('400 km', cx, cy + 4 - R * k * 0.5); g.beginPath(); g.moveTo(cx, cy - R * k * 0.62); g.lineTo(cx, cy - (R + 400 * big) * k + 2); g.strokeStyle = 'rgba(185,196,208,.5)'; g.stroke(); }
      if (L.sma > 0) { const T = TAU * Math.sqrt(L.sma ** 3 / PHYS.MU), s = { x: S.x, y: S.y, vx: S.vx, vy: S.vy }; g.beginPath(); for (let i = 0; i <= 90; i++) { if (i) A.kepler(s, T / 90); const p = sc(s.x, s.y); g.lineTo(...p); } g.strokeStyle = GREEN; g.lineWidth = 1.6; g.stroke(); }
      const [x, y] = sc(S.x, S.y); g.beginPath(); g.arc(x, y, 4, 0, TAU); g.fillStyle = OR; g.fill(); g.fillStyle = INK; g.textAlign = 'center'; g.fillText(isFinite(L.apo) ? tf('Orbit: {a} to {b} km', { a: nf(Math.max(0, L.peri / 1000)), b: nf(L.apo / 1000) }) : t('Leaving the Earth'), w / 2, h - 7, w - 8);
    } else { // height against distance, with the way it would fly on without its engines
      const a0 = (x, y, q) => R * A.wrap(Math.atan2(x, y) - A.OMP * q), pts = [], s = { x: S.x, y: S.y, vx: S.vx, vy: S.vy }; let at = S.t;
      if (S.phase !== 'pad' && L.sma > 0) for (let i = 0; i < 60; i++) { const H = Math.hypot(s.x, s.y) - RE; if (H < 0 && i) break; pts.push([a0(s.x, s.y, at), H / 1000]); A.kepler(s, 12); at += 12; }
      const X = Math.max(500, a0(S.x, S.y, S.t) * 1.45), Y = Math.max(260, L.h / 1000 * 1.15), sx = (x) => 10 + x / X * (w - 20), sy = (y) => h - 20 - y / Y * (h - 34);
      g.fillStyle = 'rgba(70,110,150,.35)'; g.fillRect(0, sy(100), w, h); g.fillStyle = '#3D5B45'; g.fillRect(0, sy(0), w, h); g.setLineDash([5, 5]); g.beginPath(); g.moveTo(0, sy(200)); g.lineTo(w, sy(200)); g.strokeStyle = GREEN; g.stroke(); g.setLineDash([]); g.fillStyle = GREEN; g.textAlign = 'left'; g.fillText('200 km', 8, sy(200) - 5); g.fillStyle = SOFT; g.fillText(w < 210 ? '100 km' : t('Space begins, about 100 km'), 8, sy(100) - 5);
      g.beginPath(); for (const p of G.path) g.lineTo(sx(p[0]), sy(p[1])); g.strokeStyle = OR; g.lineWidth = 2; g.stroke(); g.setLineDash([3, 4]); g.beginPath(); for (const p of pts) g.lineTo(sx(p[0]), sy(p[1])); g.strokeStyle = INK; g.lineWidth = 1.3; g.stroke(); g.setLineDash([]);
      g.beginPath(); g.arc(sx(a0(S.x, S.y, S.t)), sy(L.h / 1000), 4, 0, TAU); g.fillStyle = OR; g.fill();
    }
  }
  // ---------------- the exercises. begin: the state to start from; check: 'ok', a reason why it failed, or nothing yet
  const CLONE = (S) => Object.assign({}, S, { prop: S.prop.slice(), drops: [], log: S.log.slice(), loss: Object.assign({}, S.loss), cmd: { turn: 0 }, old: null });
  // from here, does a good pilot still reach orbit?
  function hope(S) { const q = CLONE(S); q.help = true; q.byHand = false; for (let i = 0; i < 9000 && !q.seen && q.phase !== 'end'; i++) { A.pilot(q); A.step(q, 0.1); if (q.k === q.n - 1 && q.prop[q.k] <= 0) break; } return !!q.seen; }
  const lost = (S) => (S.phase === 'end' ? S.end : S.phase === 'push' && !S.seen && S.k === S.n - 1 && S.prop[S.k] <= 0 ? 'dry' : '');
  const toOrbit = (S, L) => (S.seen && L.peri > A.SAFE ? 'ok' : lost(S));
  const EX = {
    lift: { begin: () => A.start(), check: (S, L) => (L.h > 10000 ? 'ok' : lost(S)) },
    tip: { begin: () => A.start(), check: (S, L) => (S.emptyT ? (hope(S) ? 'ok' : L.path < 65 * Math.PI / 180 ? 'steep' : 'flat') : lost(S)) },
    stage: { begin: () => { const S = A.start(); while (S.t < 140) { A.pilot(S); A.step(S); } S.old = null; S.cmd.turn = 0; return S; }, check: (S, L) => (S.k && S.on && L.vh > 4000 ? 'ok' : !S.k && S.emptyT && S.t - S.emptyT > 40 ? 'late' : lost(S)) },
    orbit: { begin: () => Object.assign(A.start(), { byHand: true }), check: toOrbit },
    higher: { goal: 400000, begin: () => A.ring(200000), check: (S, L) => (S.phase === 'end' || L.peri < 100000 ? 'low' : !S.on && L.peri > 380000 && L.apo < 420000 ? 'ok' : S.prop[0] <= 0 ? 'spent' : '') },
    own: { begin: () => A.start(G.R), check: toOrbit },
    home: { begin: () => B0.home(), check: (S, L) => (S.phase === 'end' ? (S.end === 'home' ? 'ok' : S.end) : !S.k && S.prop[0] <= 0 && L.peri > 100000 ? 'stuck' : '') },
    land: { begin: () => B0.land(), check: (S) => (S.phase === 'end' ? (S.end === 'landed' ? 'ok' : S.end) : '') },
  };
  EX.dock = { begin: () => B0.dock(), check: (S) => (S.phase === 'end' ? (S.end === 'docked' ? 'ok' : S.end === 'low' ? 'sunk' : S.end) : S.prop[0] <= 0 ? 'empty' : '') };
  EX.moon = { begin: () => M0.start(), check: (S) => (S.phase === 'end' ? (S.end === 'landed' ? 'ok' : 'moon-' + S.end) : '') };
  // "Show me", where it is not simply the pilot of the whole flight
  const demo = { moon: M0.pilot, dock: B0.pilot, home: B0.pilot, land: B0.pilot, lift: (S) => { A.pilot(S); S.cmd.turn = 0; }, higher: (S) => A.hop(S, EX.higher.goal + 1000) };
  const mm = (x) => Math.floor(x / 60) + ':' + String(Math.floor(x % 60)).padStart(2, '0'), once = (L) => Math.round(TAU * Math.sqrt(L.sma ** 3 / PHYS.MU) / 60);
  const st0 = (S) => S.st[0].prop - S.prop[0];
  // the card at the end of an exercise: [title, text]
  function verdict(c, S, L) {
    const st = S.st[S.k];
    if (c === 'ok') return {
      lift: () => [t('It flies!'), tf('The rocket is {h} km up, after {s} seconds. At launch its engines pushed {a} times its weight. {f} t of fuel and oxygen are gone since then, so the rocket is lighter, and it gains speed faster and faster.', { h: nf(L.h / 1e3), s: nf(S.t), a: nf(S.st[0].T0 / (S.m0 * PHYS.G0), 1), f: nf((S.st[0].prop - S.prop[0]) / 1e3) })],
      tip: () => [t('Just right'), tf('The first stage is empty, {h} km up. The rocket now flies more sideways than up, at {v} km/s, and from here it can reach orbit. You tipped it over only a little. Gravity did the rest.', { h: nf(L.h / 1e3), v: nf(Math.hypot(S.vx, S.vy) / 1e3, 1) })],
      stage: () => [t('Off with the empty stage'), tf('Without the empty stage the rocket is {a} t lighter. One small engine is now enough to take it past 4 km/s. With {a} t of empty tanks still on its back, it would never reach orbit.', { a: nf(S.st[0].dry / 1e3) })],
      orbit: () => [t('You are in orbit!'), tf('The engine is off, and yet you don’t fall down. You do fall, all the time. But you fly sideways at {v} km/s, so fast that the Earth curves away below you just as quickly. You are now between {a} and {b} km up, and go around once every {m} minutes.', { v: nf(L.vh / 1e3, 1), a: nf(L.peri / 1e3), b: nf(L.apo / 1e3), m: once(L) })],
      higher: () => [t('A higher orbit'), tf('The satellite now flies between {a} and {b} km up. Both pushes were forwards, and {f} kg of fuel was enough. And yet it is slower than before: {v} km/s in place of 7.8. The higher the orbit, the slower.', { a: nf(L.peri / 1e3), b: nf(L.apo / 1e3), f: nf(S.st[0].prop - S.prop[0]), v: nf(L.vh / 1e3, 1) })],
      own: () => [t('Your rocket is in orbit!'), tf('It carries {p} t and flies between {a} and {b} km up. {f}% of the fuel in its last stage is left.', { p: nf(S.R.payload / 1e3, S.R.payload % 1e3 ? 1 : 0), a: nf(L.peri / 1e3), b: nf(L.apo / 1e3), f: nf(S.prop[S.k] / st.prop * 100) })],
      home: () => [t('Home again'), tf('The capsule comes down under its parachutes at {v} km/h. The engine took away only {a} m/s of its speed. The air did all the rest: at its hardest it pushed with {g} times the weight, and the shield became about {c} °C hot.', { v: nf(L.V * 3.6), a: nf(310 * PHYS.G0 * Math.log(S.m0 / (S.m0 - st0(S)))), g: nf(S.gmax, 1), c: nf(Math.round(B0.temp(S.hotmax) / 50) * 50) })],
      land: () => [t('The first stage is back'), tf('It touched down at {v} km/h, {m} m from the middle of the ship, with {f} t of fuel and oxygen left. Now it can fly again.', { v: nf(S.hit * 3.6), m: nf(Math.abs(S.miss)), f: nf(S.prop[0] / 1e3, 1) })],
      dock: () => [t('Docked!'), tf('You touched the station at {v} centimetres per second, {m} cm from the middle of the port. Hooks now pull both together, and after a check for leaks the hatch can open. All your pushes together used {f} kg of fuel.', { v: nf(S.hit * 100), m: nf(Math.abs(S.miss) * 100), f: nf(800 - S.prop[0]) })],
      moon: () => [t('You are on the Moon!'), tf('You touched down at {v} m/s. That is as gentle as a step down. The fuel left would have been enough for {s} more seconds. No air helped you: the engine alone took away all your speed.', { v: nf(S.hit, 1), s: nf(S.prop[0] / (M0.mass(S) * M0.g / (S.st[0].ispv * PHYS.G0))) })],
    }[G.ex]();
    const own = G.ex === 'own';
    return {
      'moon-hard': () => [t('Too hard'), tf('You hit the ground at {v} m/s. The legs can take 3. Sink slower in time: on the Moon there is no air that brakes with you.', { v: nf(S.hit, 1) })],
      'moon-dry': () => [t('Out of fuel'), t('The engine stopped before you were down. Choose a place sooner, and do not wait too long above it.')],
      'moon-slide': () => [t('It tipped over'), tf('You came down softly enough, but still flew sideways at {v} m/s. A foot catches on the ground, and the lander falls over. Stop above the place first, and then sink.', { v: nf(Math.abs(S.slip), 1) })],
      'moon-leaning': () => [t('It tipped over'), t('The lander was tilted when it touched the ground. Let go of the arrows before you touch down, and it stands upright by itself.')],
      'moon-rough': () => [t('Not a good place'), t('Here the ground is steep or full of rocks, and the lander cannot stand. Fly on until the ring on the ground is green.')],
      'moon-missed': () => [t('You flew past'), t('You started the engine too late. It needs about 500 km to brake, and the landing place is now too close. Start it as soon as the orange button lights up.')],
      'moon-gone': () => [t('Too far away'), t('You left the landing place. Stay close to it, and look for the green ground on the map.')],
      ground: () => [t('It came back down'), t('The rocket tipped over too far and fell back to the ground. Fly straight up at first, then tip over only a little.')],
      air: () => [t('It fell back into the air'), t('It was not fast enough sideways to stay up. Tip over a little less at the start, drop empty stages at once, and keep the nose on the green gate.')],
      dry: () => [t('Out of fuel'), own && A.verdict(G.o).say !== 'orbit' ? tf('It got to {v} km/s, but a low orbit needs 7.8. This rocket cannot do it, not even with a perfect flight. Change it in the Rocket builder.', { v: nf(L.vh / 1e3, 1) }) : L.vh > L.vc - 30 ? t('It is fast enough, but its path still dips into the air. Keep the nose closer to the green gate next time.') : tf('At {v} km/s it is too slow to stay up. Keep the nose closer to the green gate next time, so that no fuel is wasted.', { v: nf(L.vh / 1e3, 1) })],
      heavy: () => [t('It does not move'), t('The engines push with all they have, but the rocket weighs more than that. It needs more engines or less fuel.')],
      slow: () => [t('The clamps do not let go'), t('The engines push hardly more than the rocket weighs. It would rise so slowly that the wind could blow it against the tower. It needs more engines or less fuel.')],
      steep: () => [t('Too steep'), t('The first stage is empty, but the rocket flies almost straight up. It will fall back before it is fast enough sideways. Tip over a little more next time.')],
      flat: () => [t('Too flat'), t('The rocket tipped over too far, and is still deep in the air. It cannot get out from here. Tip over less next time.')],
      late: () => [t('You waited too long'), tf('For 40 seconds the rocket has carried {a} t of empty tanks, without any engine running. Gravity has slowed it down all that time. Drop the stage as soon as it is empty.', { a: nf(S.st[0].dry / 1e3) })],
      low: () => [t('Its orbit dips into the air'), t('You pushed backwards, or up and down. That lowers the other side of the orbit. Point the nose the way you fly, on the green gate, and push again.')],
      stuck: () => [t('It stays in orbit'), t('The fuel is gone, and the orbit does not reach down into the air. Turn the engine against the way you fly, on the green gate, before you start it.')],
      module: () => [t('The shield was still covered'), t('The heat shield sits under the service module. Drop the module before the air gets thick, or the heat reaches the capsule from the wrong side.')],
      torn: () => [t('The parachutes tore'), t('The capsule was still too fast. Wait until it falls slower than 1,000 km/h. The air does that by itself.')],
      splash: () => [t('Without parachutes'), tf('The capsule hit the sea at {v} km/h. The air alone cannot make it slower than that. Open the parachutes below 10 km.', { v: nf(L.V * 3.6) })],
      hot: () => [t('Too hot'), t('It fell into the thick air too fast, and the heat was too much for the stage. Start the three engines about 65 km up, and stop them at about 1,000 m/s.')],
      crash: () => [t('Too fast'), S.prop[0] <= 0 ? t('The fuel ran out before it was down. Stop the three engines sooner, and start the landing engine later.') : S.used && S.used[1] > 1 ? tf('It hit the ship at {v} km/h. The landing engine was started too late to stop the fall.', { v: nf(S.hit * 3.6) }) : tf('It came down at {v} km/h. Without the landing engine the air alone cannot stop it.', { v: nf(S.hit * 3.6) })],
      beside: () => [t('Next to the ship'), tf('A soft landing, but {m} m from the middle of the ship: in the sea. {x}', { m: nf(Math.abs(S.miss)), x: S.miss > 0 ? t('It flew too far. Brake a little earlier or longer with the three engines.') : t('It came down short. Brake a little later or shorter with the three engines.') })],
      early: () => [t('It goes up again'), t('The landing engine was started too early. Even at its lowest it pushes harder than the empty stage weighs, so the stage cannot hover. It must stop falling exactly at the deck.')],
      wide: () => (B0.gap(S, L) > 0 ? [t('The station is still ahead'), t('You pushed too early. The higher you are, the slower you fly, so you cannot catch up any more. Wait below until the dotted line on the map ends at the station.')] : [t('You are ahead of the station'), t('You pushed too late, or too long. Push when the dotted line on the map ends at the station, and stop when your orbit reaches 400 km.')]),
      past: () => [t('You passed each other'), t('You were close, but not equally fast. At the top you are still too slow to stay there. Push a second time until you fly as fast as the station.')],
      under: () => [t('Too late for the first push'), t('Down here you are faster than the station. If you rise now, you come out in front of it. Start the first push when it is about 47 km ahead.')],
      sunk: () => [t('Its orbit dips into the air'), t('That was too much. Two short pushes forwards are enough.')],
      hard: () => [t('Too hard'), tf('You hit the port at {v} m/s. A real station weighs 420 t and is thin-walled: more than about 0.3 m/s can break something. Brake earlier.', { v: nf(Math.hypot(S.hit, S.slip), 1) })],
      off: () => [t('Beside the port'), tf('You were {m} m too {x}. The rings must meet within half a metre. Get onto the green line first, and only then come closer.', { m: nf(Math.abs(S.miss), 1), x: S.miss > 0 ? t('high') : t('low') })],
      away: () => [t('You drifted away'), t('Without help the orbit moves you too: push forwards and you rise, push up and you fall behind. Correct early, with small pushes.')],
      empty: () => [t('Out of fuel'), t('Short pushes are enough. Without help, stop the engine yourself when your orbit reaches 400 km.')],
      spent: () => [t('Out of fuel'), t('The satellite cannot change its orbit any more. Two short pushes are enough: one now, and one half a turn later.')],
    }[c]();
  }
  function coach(L) {
    const S = G.S, auto = G.auto, last = S.k === S.n - 1;
    if (moon()) {
      if (S.phase === 'end') return ''; if (S.part === 'orbit') { const w = M0.wait(S); return w > 1 ? t('You fly round the Moon, 15 km up, at 1.7 km/s. Get ready to brake.') : w > -7 ? t('Now! Start the engine.') : t('You are late. Start the engine now.'); }
      if (S.part === 'brake') return L.V > 800 ? t('There is no air here that could brake you. Only the engine can.') : L.h > 1500 ? t('The computer still flies, as it did for Apollo.') : t('Get ready: you fly the last part yourself.');
      const x = M0.along(S), v = L.vh, stop = x + v * Math.abs(v) / 1.1, here = M0.clear(x), d = -L.vr, slow = Math.abs(v) < 1.5, side = (a) => (a > 0 ? t('Tilt to the right, to the green ground.') : t('Tilt to the left, to the green ground.')); if (S.prop[0] <= 0) return t('Out of fuel.');
      if (d > M0.most(S.feet) * 1.3 + 0.6) return t('Too fast down. Sink slower.'); if (S.feet < 14 && Math.abs(v) > 1) return v > 0 ? t('Still too fast sideways. Tilt to the left, and sink slower.') : t('Still too fast sideways. Tilt to the right, and sink slower.');
      if (slow && here) return L.vr > -0.5 && S.feet > 2 ? t('A good place. Now sink faster.') : S.feet < 14 ? t('Good. Straight down, gently.') : t('A good place. Let it sink straight down.'); const near = M0.FREE.map(([a, b]) => (x < a ? a + 14 - x : x > b ? b - 14 - x : 0)).sort((a, b) => Math.abs(a) - Math.abs(b))[0];
      if (!M0.clear(stop)) return S.feet < 40 ? t('Not here. Sink slower, and fly on to the green ground.') : slow || v * near < 0 ? side(near) : t('Below you are a crater and rocks. Fly on to the green ground.'); return v > 0 ? t('Now stop above the green ground: tilt to the left.') : t('Now stop above the green ground: tilt to the right.');
    }
    if (docking()) {
      if (S.part === 'meet') {
        const w = S.pushes ? 0 : B0.wait(S, L); if (S.on) return S.pushes < 2 ? (S.help ? t('Your orbit rises on the other side of the Earth. At 400 km the engine stops by itself.') : t('Your orbit rises on the other side of the Earth. Stop at 400 km.')) : t('Now you become as fast as the station.');
        if (!S.pushes) return w > 60 ? t('You fly lower than the station, and so you are faster. You gain 34 m every second.') : w > 6 ? t('Get ready for the first push.') : w > -20 ? t('Now! Start the engine.') : t('You are late. Start the engine now.');
        return S.pushes > 1 ? t('As high and as fast as the station.') : B0.due(S, L) ? t('As high as the station, but still too slow to stay here. Push once more.') : t('Now you rise for half a turn, and you become slower on the way.');
      }
      const q = S.rel, d = -q.x, v = B0.pace(d), low = q.y < 0; if (q.vx > v * 1.3 + 0.06) return t('Too fast. Brake.'); if (Math.abs(q.y) > (d < 25 ? B0.DOCK.wide : 1.5)) return Math.abs(q.vy) > 0.15 && q.vy * q.y < 0 ? t('Good. Stop on the green line.') : low ? t('You are below the green line. Push up.') : t('You are above the green line. Push down.');
      return d < 6 && q.vx > B0.DOCK.soft - 0.01 ? t('Too fast. Brake.') : q.vx < 0.03 ? t('Push forwards, gently.') : d > 45 ? t('The closer you come, the slower you must be.') : d > 6 ? t('In line. Touch it at less than 0.3 m/s.') : d > 2.5 ? t('Almost there. Keep still.') : t('A gentle touch, and the latches catch.');
    }
    if (G.ex === 'home') {
      const off = Math.abs(A.wrap(B0.back(L) - L.tilt));
      if (!S.k) {
        if (S.on) return off > 1 ? t('This makes you faster. Stop, and turn around first.') : L.peri > B0.DIP + 4000 ? t('The engine brakes. On the other side of the Earth your orbit sinks. Stop when it reaches down to 50 km.') : t('Low enough: stop the engine.');
        if (L.peri < 90000) return t('Drop the service module. The heat shield is under it.');
        return off > 0.25 ? t('Turn around first: the engine must push against the way you fly.') : t('Now start the engine. It takes away a little of your speed.');
      }
      if (S.open) return L.h > 3000 ? t('Small parachutes first. They make the capsule slow enough for the large ones.') : t('Three large parachutes. Each is wider than a tennis court is long.');
      if (L.h > 135000) return t('Now you fall towards the air.');
      if (L.h > 90000) return t('Here the air is still so thin that it hardly brakes.');
      if (L.V > 1500) return t('The shield glows. The capsule leans a little and glides, and so it brakes gently.');
      return L.V > 300 ? t('Still too fast for parachutes. Wait.') : L.h > 11000 ? t('Slow enough. Open the parachutes below 10 km.') : t('Open the parachutes.');
    }
    if (G.ex === 'land') {
      const first = S.used && S.used[3] > 0.5;
      if (B0.high(L)) {
        if (S.on) return L.V > 1080 ? t('Three engines brake, so that the air does not get too hot. Stop at 1,000 m/s.') : t('Slow enough: stop the engines, and save the rest for the landing.');
        return first ? t('Only the air brakes now. The fins steer towards the ship.') : L.h > 67000 ? t('The empty stage falls, engines first, faster and faster. Get ready.') : t('Start the three engines: thick air is coming.');
      }
      if (S.on) return t('The engine sets its thrust by itself, so that the fall ends at the deck. Leave it on.');
      return L.h < 8000 && B0.stops(S, 0.74) < 60 ? t('Now! Start the landing engine.') : L.h < 8000 ? t('Wait. Started too early, the engine would lift the stage up again.') : t('Only the air brakes now. The fins steer towards the ship.');
    }
    if (G.ex === 'higher') {
      const up = L.apo > 380000;
      if (S.on) return !up || L.peri > 380000 ? t('Every second adds 1 m/s, and the other side of the orbit rises.') : L.apo > 420000 ? t('That is higher than 400 km. Stop the engine.') : L.h > 300000 ? t('Now the low side rises. Stop at 400 km.') : t('Stop when the highest point reaches 400 km.');
      if (L.apo > 420000) return t('Too high. Turn around, and push backwards for a moment when you are on the low side.');
      return !up ? t('Start the engine, with the nose the way you fly.') : L.apo - L.h > 200 ? t('Now wait until you are at the top, half a turn from here.') : t('You are at the top. Push forwards once more.');
    }
    if (S.phase === 'pad') return S.count ? t('Engines on. The clamps hold until they push at full strength.') : auto ? '' : { lift: t('Press Launch.'), tip: t('Press Launch. After 12 seconds, tip over a little to the right.') }[G.ex] || t('Your aim: 200 km up, and 7.8 km every second sideways.');
    if (S.phase === 'up') {
      if (S.prop[0] <= 0) return S.n === 1 ? t('Out of fuel.') : auto ? t('The first stage is empty.') : t('The first stage is empty: drop it.');
      if (G.ex === 'lift') return S.t < 8 ? t('The engines push harder than the rocket weighs, so it goes up.') : t('Straight up, out of the thick air. You need not steer.');
      if (G.ex === 'stage') return t('The first stage is almost empty. Get ready.');
      if (S.t < S.t1) return t('Straight up first, out of the thick air.');
      if (!S.tipped || S.t < S.t1 + 12) return auto ? t('Now it tips over a little, to the east.') : S.help ? t('Tip over a little to the right, to the green gate.') : tf('Tip over a little to the right: about {d} degrees.', { d: nf(S.tip * 180 / Math.PI) });
      return S.help ? t('Hands off now: the nose follows the wind, and gravity bends the path.') : t('Keep the nose in the wind: on the white ring.');
    }
    if (S.phase === 'coast') return t('The empty stage falls away. The next engine starts in a moment.');
    if (S.phase === 'push') {
      if (S.seen) return L.peri > A.SAFE ? t('In orbit, engine off. You keep falling, and the Earth keeps curving away.') : t('Your orbit now dips into the air.');
      if (S.prop[S.k] <= 0) return last ? t('No fuel left, and not fast enough to stay up.') : auto ? t('This stage is empty.') : t('This stage is empty: drop it.');
      if (!S.on) return t('Engine off. You are not in orbit yet.');
      if (L.peri > A.SAFE) return t('You are in orbit: stop the engine!');
      return S.help ? (auto ? t('Now mostly sideways: speed keeps you up, not height.') : t('Keep the nose on the green gate. Now it is speed you need.')) : t('Push sideways. Stop the engine once the lowest point passes 150 km.');
    }
    return '';
  }
  // the steps of an exercise, and how far along it is: [names, number]
  function steps(S, L) {
    const first = t('Launch'), tip = t('Tip over'), drop = t('Drop the stage');
    if (G.ex === 'lift') return [[first, t('Climb to 10 km')], S.phase === 'pad' ? 0 : 1];
    if (G.ex === 'tip') return [[first, tip, t('Until the stage is empty')], S.phase === 'pad' ? 0 : S.t < S.t1 + 12 ? 1 : 2];
    if (G.ex === 'stage') return [[drop, t('Reach 4 km/s')], S.k ? 1 : 0];
    if (G.ex === 'higher') { const up = L.apo > 380000; return [[t('First push'), t('Half a turn'), t('Second push')], !up ? 0 : L.peri > 210000 || L.h > 392000 ? 2 : S.on ? 0 : 1]; }
    if (moon()) return [[t('Start the engine'), t('Brake'), t('Find a place'), t('Touch down')], S.part === 'orbit' ? 0 : S.part === 'brake' ? 1 : S.feet > 25 ? 2 : 3];
    if (docking()) return [[t('Catch up'), t('First push'), t('Half a turn'), t('Second push'), t('Dock')], S.part === 'near' || S.phase === 'end' ? 4 : !S.pushes ? (B0.wait(S, L) < 6 ? 1 : 0) : S.pushes > 1 ? 3 : S.on ? 1 : B0.due(S, L) ? 3 : 2];
    if (G.ex === 'home') return [[t('Turn around'), t('Brake'), t('Drop the module'), t('Through the air'), t('Parachutes')], S.k ? (S.open || (L.h < 11000 && L.V < 300) ? 4 : 3) : L.peri < 90000 && !S.on ? 2 : S.on || Math.abs(A.wrap(B0.back(L) - L.tilt)) < 0.25 ? 1 : 0];
    if (G.ex === 'land') return [[t('First braking'), t('Through the air'), t('Land')], !B0.high(L) ? (S.on || B0.stops(S, 0.74) < 60 ? 2 : 1) : S.used && S.used[3] > 0.5 && !S.on ? 1 : 0];
    if (S.seen) return [[first, tip].concat(Array(S.n - 1).fill(drop), t('Reach orbit'), t('Stop the engine')), S.n + 3]; const list = [first, tip].concat(Array(S.n - 1).fill(drop), t('Reach orbit'), t('Stop the engine')); return [list, S.phase === 'pad' ? 0 : S.phase === 'up' ? (S.t < S.t1 + 12 ? 1 : 2) : L.peri > A.SAFE ? S.n + 2 : S.k + 2];
  }
  // Is there nothing to do for a while? Then [how fast time may run, seconds of flight until the next decision]
  function ahead(S, L) {
    const fuel = G.rate.fuel > 1 ? S.prop[S.k] / G.rate.fuel : 0; if (!G.go || G.over || G.wait || ['pad', 'coast', 'end'].includes(S.phase)) return null;
    if (G.ex === 'lift') return [6, 1e9]; if (moon()) return S.part === 'brake' ? [30, S.left - 5] : null;
    if (docking()) { if (S.part === 'near') { const q = S.rel; return -q.x > 14 && q.vx > 0.1 && q.vx < B0.pace(-q.x) * 1.3 + 0.06 && Math.abs(q.y) < 1 ? [4, (-q.x - 12) / q.vx] : null; } return S.on || S.pushes > 1 ? null : S.pushes ? (B0.due(S, L) ? null : [200, A.toTop(S) - 5]) : B0.wait(S, L) > 9 ? [200, B0.wait(S, L) - 8] : null; }
    if (G.ex === 'home') {
      if (!S.k) return S.on && G.rate.peri < -1 && L.peri > 60000 ? [6, (L.peri - 60000) / -G.rate.peri] : null;
      if (S.open) return L.h > 60 ? [20, (L.h - 45) / Math.max(5, -L.vr)] : null; if (L.h > 136000) return [200, (L.h - 135000) / Math.max(20, -L.vr)]; return L.h > 11000 ? [20, (L.h - 10500) / Math.max(20, -L.vr)] : null;
    }
    if (G.ex === 'higher') { const up = L.apo > 380000; if (S.on) return !up ? (G.rate.apo > 1 ? [6, (380000 - L.apo) / G.rate.apo] : null) : L.h > 300000 && G.rate.peri > 1 && L.peri < 370000 ? [6, (370000 - L.peri) / G.rate.peri] : null; return up && L.apo < 420000 && L.apo - L.h > 200 ? [200, A.toTop(S) - 6] : null; }
    if (G.ex === 'land') return S.on ? (B0.high(L) ? [3, (L.V - 1130) / Math.max(5, S.acc - 8)] : null) : B0.high(L) ? (S.used && S.used[3] > 0.5 ? [4, (L.h - 7500) / Math.max(50, -L.vr)] : L.h > 67500 ? [3, (L.h - 67000) / Math.max(50, -L.vr)] : null) : [3, B0.stops(S, 0.74) / Math.max(50, -L.vr) - 4];
    if (S.phase === 'up') { if (G.ex === 'stage' || S.t > S.t1 + 14) return S.prop[0] > 0 ? [G.ex === 'stage' ? 3 : 10, fuel - 3] : null; return S.t < S.t1 - 3 ? [4, S.t1 - 2.5 - S.t] : null; }
    if (!S.on || S.seen || L.peri > A.SAFE) return null; const w = S.help ? 10 : 4; return S.k < S.n - 1 ? [w, fuel - 3] : [w, G.ex === 'stage' ? 1e9 : (L.vc - L.vh) / Math.max(1, S.acc) - 7];
  }
  // a short word when something is reached; only the first time in a flight
  function tell(k, s) { if (G.told[k]) return; G.told[k] = 1; set(el.toast, s); el.toast.classList[k === 'near' ? 'add' : 'remove']('low'); el.toast.classList.remove('in'); void el.toast.offsetWidth; el.toast.classList.add('in'); }
  function news(S, L) {
    if (S.phase === 'pad') return; if (moon()) { if (S.part === 'hand') tell('near', t('160 m up: now you fly')); if (S.part === 'hand' && S.feet < 26) tell('dust', t('Dust!')); return; } if (docking()) { if (S.part === 'near') tell('near', t('Some small pushes later: 150 m behind the station')); return; } if (!back() && !['higher', 'stage'].includes(G.ex)) { tell('off', t('Lift-off!')); if (L.V > L.air.c && S.phase === 'up') tell('mach', t('Faster than sound')); if (L.h > 100000) tell('space', t('100 km up: you are in space')); }
    if (S.k && !back()) tell('drop' + S.k, t('The empty stage is off')); if (S.fair === false && !back() && G.ex !== 'higher' && L.h > 110000) tell('fair', t('The fairing falls away')); if (G.ex === 'home' && S.k) { tell('mod', t('The service module is off')); if (L.h < 122000) tell('air', t('The first air')); if (B0.temp(S.hot) > 1000) tell('hot', t('The shield glows at 1,000 °C')); if (S.open) tell('chute', t('Parachutes!')); }
    if (G.ex === 'land' && S.legs > 0) tell('legs', t('The legs fold out'));
  }
  // near the station the camera steps back far enough to show both, and comes closer with the capsule
  function follow(S, dt) { const d = S.part === 'near' ? -S.rel.x : 0, e = S.jump ? 1 : 1 - Math.exp(-dt * 1.2), k = S.part === 'near' ? 1 : 0; S.jump = false; G.lead = mix(G.lead || 0, k * (d * 0.42 + 5), e); G.room = mix(G.room || 0, k * (14 + d * (G.asp < 1 ? 1.15 : 0.74)), e); if (!G.hand) { G.yaw = mix(G.yaw, k ? -0.72 : 0.35, e); G.tip = mix(G.tip, k ? 0.3 : 0.42, e); } }
  // above the Moon the camera shows the lander and the ground below it, from behind, so that you see where you fly
  function descend(S, L, dt) {
    const hand = S.part === 'hand', f = hand ? S.feet : 0, e = 1 - Math.exp(-dt * (hand ? 1.1 : 0.6)), tall = G.asp < 1 ? 1.25 : 1; G.room = mix(G.room || 0, hand ? 4 + f * 0.8 * tall : 0, e); G.sag = mix(G.sag || 0, hand ? f * 0.2 : 0, e); G.east = mix(G.east || 0, hand ? clamp(L.vh * 2, -30, 30) * Math.min(1, f / 60) : 0, e);
    if (!G.hand) { G.yaw = mix(G.yaw, hand ? -0.6 : -0.35, e); G.tip = mix(G.tip, hand ? mix(0.16, 0.42, clamp(f / 90, 0, 1)) : L.h > 3000 ? 0.3 : 0.4, e); }
  }
  // The camera looks for the best place by itself, until someone turns the picture
  function direct(S, L, dt) {
    if (moon()) return descend(S, L, dt); if (docking()) return follow(S, dt); if (G.hand) return; let tip = G.ex === 'higher' ? 0.45 : 0.02;
    if (G.ex === 'home') tip = S.open ? 0.12 : 0.4; else if (G.ex === 'land') tip = L.h > 9000 ? 0.08 : L.h > 700 ? 1.1 : mix(0.22, 1.1, L.h / 700); else if (G.ex !== 'higher') tip = L.h < 300 ? 0.02 : L.h < 60000 ? 0.12 : 0.22;
    const e = 1 - Math.exp(-dt * (G.ex === 'land' && L.h < 700 ? 2.5 : 0.7)); G.tip += (tip - G.tip) * e; if (G.v === 0) G.yaw += (0.35 - G.yaw) * e;
  }
  // how much of the picture the instruments leave free, and where its middle is
  function room() {
    const H = root.clientHeight || 1, top = root.getBoundingClientRect().top, still = el.ui.classList.contains('still'), narrow = root.clientWidth < 760; G.tiny = narrow; G.slim = root.clientWidth < 1060; let a = el.head.getBoundingClientRect().bottom - top + 6, b = el.bar.getBoundingClientRect().top - top - 6;
    el.map.style.top = el.why.style.top = narrow ? a - 2 - (el.ui.getBoundingClientRect().top - top) + 'px' : '';
    if (still && narrow) { const c = el.card.hidden ? el.intro : el.card; a = 56; b = c.hidden ? b : c.getBoundingClientRect().top - top - 6; } else if (still) a = 20; if (!(b - a > 90)) { a = 0; b = H; }
    G.gap = b - a; G.want = [1 - (a + b) / H, clamp(0.66 * H / G.gap, 0.85, 2.1)]; if (!G.placed) { [G.shift, G.fit] = G.want; G.placed = true; }
  }
  const set = (e, s) => { if (e.textContent !== s) e.textContent = s; }, wide = (e, x) => { e.style.width = clamp(x * 100, 0, 100).toFixed(1) + '%'; };
  const quick = (v) => (v < 1000 ? nf(v) + ' m/s' : nf(v / 1000, G.tiny ? 1 : 2) + ' km/s');
  function panel() {
    if (!el.time) return; const S = G.S, L = A.look(S), n = by().next(S), cap = S.st[S.k].prop, high = G.ex === 'higher', home = G.ex === 'home', dk = docking(), mn = moon(), md = low2(), nr = near2(), up = S.phase === 'pad' || S.phase === 'up', g = (S.acc || 0) / PHYS.G0;
    room(); const plot = S.phase !== 'pad' && (back() || dk || mn || high || L.h > 1500 || S.phase !== 'up'); el.map.hidden = !plot; if (plot) map(L);
    const sec = home || dk || mn ? S.t - S.t0 : S.t; set(el.time, S.phase === 'pad' ? '0:00' : sec < 5999 ? mm(sec) : mm(sec / 60) + ' h'); set(el.hl, dk ? t('Distance') : t('Height')); if (dk) { const d = nr ? Math.max(0, -S.rel.x) : Math.abs(B0.gap(S, L)); set(el.hv, nr ? nf(d, d < 10 ? 1 : 0) + ' m' : km(d) + ' km'); wide(el.hb, nr ? d / 150 : d / B0.DOCK.lead); } else set(el.hv, L.h < 1000 ? nf(Math.max(0, L.h)) + ' m' : km(L.h) + ' km'); if (!dk) wide(el.hb, L.h / (high || home ? 400000 : G.ex === 'land' ? 75000 : G.ex === 'lift' ? 10000 : A.GOAL));
    const v = up || G.ex === 'land' || (home && L.air.rho) ? L.V : L.vh; set(el.sl, up || back() ? t('Speed') : t('Sideways')); set(el.vv, quick(v)); wide(el.vb, v / (home ? 7700 : G.ex === 'land' ? 2200 : L.vc));
    if (dk) { set(el.sl, nr ? t('Approach') : t('Height')); set(el.vv, nr ? nf(S.rel.vx, 2) + ' m/s' : km(L.h) + ' km'); wide(el.vb, nr ? S.rel.vx / 2 : (L.h - 370000) / 30000); el.vb.parentNode.classList.toggle('low', nr && S.rel.vx > B0.pace(-S.rel.x) * 1.3 + 0.06); } else el.vb.parentNode.classList.remove('low');
    const air = home && S.k, push = (q) => (G.slim ? nf(q, 1) + ' ×' : tf('{x} × weight', { x: nf(q, 1) })); set(el.tl, air ? t('Braking') : t('Thrust')); set(el.tv, air ? push(S.brake) : S.thr > 0 && g ? push(g) : t('off')); wide(el.tb, (air ? S.brake : S.thr > 0 ? g : 0) / 5);
    if (dk) { set(el.tl, nr ? t('At most') : t('Speed')); set(el.tv, nr ? nf(B0.pace(-S.rel.x), 2) + ' m/s' : nf(L.vh) + ' m/s'); wide(el.tb, nr ? B0.pace(-S.rel.x) / 2 : (L.vh - 7600) / 120); }
    if (mn) { const h = md ? S.feet : L.h, one = (q) => nf(Math.abs(q) < 0.05 ? 0 : q, 1) + ' m/s'; set(el.hv, h < 1000 ? nf(h, h < 10 ? 1 : 0) + ' m' : km(h) + ' km'); wide(el.hb, md ? h / 160 : h / 15500); set(el.sl, md ? t('Sideways') : t('Speed')); set(el.vv, md ? one(L.vh) : quick(L.V)); wide(el.vb, md ? Math.abs(L.vh) / 14 : L.V / 1700); set(el.tl, md ? t('Falling') : t('Thrust')); set(el.tv, md ? one(-L.vr) : S.thr > 0 ? nf(S.thr * 100) + '%' : t('off')); wide(el.tb, md ? -L.vr / 8 : S.thr); el.vb.parentNode.classList.toggle('low', md && h < 14 && Math.abs(L.vh) > 1); }
    el.tb.parentNode.classList.toggle('low', md && -L.vr > M0.most(S.feet) * 1.3 + 0.6);
    if (air) { const T = B0.temp(S.hot); set(el.fl, t('Shield')); set(el.fv, nf(Math.round(T / 20) * 20) + ' °C'); wide(el.fb, T / 1500); } else { set(el.fl, t('Fuel')); set(el.fv, nf(S.prop[S.k] / cap * 100) + '%'); wide(el.fb, S.prop[S.k] / cap); } el.fb.parentNode.classList.toggle('low', !air && S.prop[S.k] / cap < 0.1);
    const [list, i] = steps(S, L), key = G.ex + list.length + '/' + i; if (G.step !== key) { G.step = key; el.steps.innerHTML = list.map((x, j) => `<li class="${j < i ? 'was' : j === i ? 'now' : ''}"${j === i ? ' aria-current="step"' : ''}><i>${j < i ? '✓' : j + 1}</i><span></span></li>`).join(''); el.steps.querySelectorAll('span').forEach((e, j) => { e.textContent = list[j]; }); }
    set(el.say, G.go && !G.over && !G.wait ? coach(L) : ''); const live = G.go && !G.over && !G.wait && !G.pause && !(S.seen && !back() && !dk && !high && !G.free);
    el.go.hidden = !live || !n || G.auto; if (n) set(el.go, { launch: t('Launch'), chute: t('Open the parachutes'), drop: home ? t('Drop the service module') : S.n > 2 && S.k ? t('Drop the second stage') : t('Drop the first stage'), engine: G.ex === 'land' && B0.high(L) ? (S.on ? t('Stop the engines') : t('Start three engines')) : G.ex === 'land' && !S.on ? t('Start the landing engine') : S.on ? t('Stop the engine') : t('Start the engine') }[n]);
    const now = (dk && B0.due(S, L)) || (mn && n === 'engine' && M0.wait(S) < 1) || n === 'launch' || n === 'drop' || (n === 'chute' && L.V < 300 && L.h < 11000) || (n === 'engine' && (dk || mn ? false : S.on && !back() && !high ? L.peri > A.SAFE : (home && !S.k && (S.on ? L.peri < B0.DIP + 4000 : L.peri > 90000 && Math.abs(A.wrap(B0.back(L) - L.tilt)) < 0.25)) || (G.ex === 'land' && (B0.high(L) ? (S.on ? L.V < 1080 : L.h < 67000 && !(S.used && S.used[3] > 0.5)) : !S.on && B0.stops(S, 0.74) < 60)) || (high && (S.on ? (L.h < 300000 ? L.apo > 399000 : L.peri > 388000 || L.apo > 410000) : L.apo < 380000 || (L.apo - L.h < 200 && L.peri < 380000))))); el.go.classList.toggle('quiet', !now);
    const a = live && !G.auto ? ahead(S, L) : null; el.ff.hidden = !(G.ff && live && !G.auto) && !(a && a[1] > 4); el.ff.setAttribute('aria-label', t('Skip ahead')); el.ff.title = t('Skip ahead'); set(el.fft, G.ff ? tf('Time ×{n}', { n: Math.max(1, Math.round(G.speed)) }) : t('Skip ahead')); el.ff.setAttribute('aria-pressed', G.ff);
    const st = steered(S) && live && !G.auto; el.left.hidden = el.right.hidden = !st; el.bar.classList.toggle('both', st && (nr || md || !el.go.hidden)); el.lup.hidden = el.ldn.hidden = !(st && (nr || md)); for (const [e, x] of [[el.left, nr ? t('Brake') : t('Tilt left')], [el.right, nr ? t('Forwards') : t('Tilt right')], [el.lup, !mn ? t('Up') : S.help ? t('Sink slower') : t('More thrust')], [el.ldn, !mn ? t('Down') : S.help ? t('Sink faster') : t('Less thrust')]]) if (e.getAttribute('aria-label') !== x) e.setAttribute('aria-label', x); el.left.disabled = el.right.disabled = S.phase === 'pad'; set(el.auto, G.auto && live ? (G.speed > 1.5 ? tf('Flying by itself, time ×{n}', { n: Math.round(G.speed) }) : t('Flying by itself')) : ''); el.mine.hidden = !(G.auto && live);
    set(el.big, S.phase === 'pad' && S.count ? String(Math.max(1, Math.ceil(3 - S.count))) : ''); set(el.helpt, S.help ? t('Help: on') : t('Help: off')); el.help.setAttribute('aria-pressed', S.help); el.pcard.hidden = !G.pause || !!G.over || reading(); el.up.setAttribute('aria-expanded', !el.list.hidden); if (G.go) notes(S, L); el.why.hidden = !G.go || G.at < 0 || !!G.over || reading() || !!(G.pause); el.cw.hidden = !G.over || G.at < 0;
    for (const [e, on, x, y] of [[el.sound, G.sound, t('Sound: on'), t('Sound: off')], [el.full, full(), t('Small again'), t('Full screen')]]) { e.classList.toggle('on', !!on); e.setAttribute('aria-label', on ? x : y); e.title = on ? x : y; }
    root.classList.toggle('play', !!live); root.classList.toggle('rest', !!G.pause);
  }
  // has the exercise ended? Then the flight waits behind the card.
  function look() {
    if (!G.go || G.over || G.free) return; const S = G.S, L = A.look(S);
    if (!G.wait) { const c = EX[G.ex].check(S, L); if (!c) return; G.res = [c, ...verdict(c, S, L)]; G.wait = 1.6; G.speed = 1; G.ff = false; S.cmd.turn = 0; G.auto = false; chime(c === 'ok'); tell('end', G.res[1]); return; } // a moment to see what happened, then the card
    if (G.wait > 0.01) return; const [c, a, b] = G.res, ok = c === 'ok'; G.over = c; set(el.ct, ok && G.shown ? t('That is how it goes') : a); set(el.cp, b); card('end');
    el.on.hidden = !ok || !['orbit', 'own', 'moon'].includes(G.ex); el.on.textContent = t('Look around'); el.again.textContent = ok ? (G.shown ? t('Now you') : t('Fly again')) : t('Try again'); el.again.classList.toggle('go2', !ok || G.shown); if (el.link) el.card.querySelector('div').removeChild(el.link); el.link = null;
    const to = ok && !G.shown ? G.o0.next : G.ex === 'own' ? G.o0.change : null; if (to) { const x = document.createElement('a'); x.href = to[0]; x.textContent = to[1]; if (ok) x.className = 'go2'; el.link = x; el.card.querySelector('div').append(x); }
    if (ok && !G.shown && G.o0.done) G.o0.done(G.ex); panel(); el.again.focus({ preventScroll: true });
  }
  // ---------------- the lessons in the flight: when a moment comes that a lesson explains, a button offers its moving picture
  // exercise: [has the moment come?, lesson, step], in the order of the flight
  const up = (h) => (S, L) => S.phase !== 'pad' && L.h > h, NOTES = {
    lift: [[(S) => S.phase === 'pad', 'engine', 6], [(S) => S.phase !== 'pad' && S.t > 2, 'push', 2], [up(1200), 'push', 5], [up(5000), 'push', 6]],
    tip: [[(S) => S.phase === 'pad', 'climb', 1], [(S) => S.t > S.t1 - 4, 'climb', 2], [(S) => S.t > 58, 'climb', 3], [(S) => S.t > 110, 'push', 6]],
    stage: [[() => true, 'stages', 1], [(S) => S.k > 0, 'stages', 3], [(S, L) => S.k > 0 && L.vh > 2900, 'nozzle', 6]],
    orbit: [[(S) => S.phase === 'pad', 'equation', 1], [(S) => S.t > S.t1 - 4, 'climb', 2], [(S) => S.t > 58, 'climb', 3], [(S) => S.k > 0, 'stages', 4], [(S, L) => S.k > 0 && L.vh > 4000, 'climb', 5], [(S) => S.seen, 'fall', 3]],
    higher: [[() => true, 'change', 1], [(S, L) => !S.on && L.apo > 380000, 'change', 2], [(S, L) => !S.on && L.peri > 380000, 'change', 3]],
    dock: [[() => true, 'dock', 2], [(S, L) => S.pushes > 0 || B0.wait(S, L) < 300, 'dock', 3], [(S) => S.pushes > 0 && !S.on, 'dock', 4], [(S) => S.part === 'near', 'dock', 5], [(S) => S.part === 'near' && S.rel.x > -30, 'dock', 6]],
    moon: [[() => true, 'moon', 2], [(S) => S.part !== 'orbit', 'moon', 3], [(S) => S.part === 'hand', 'moon', 4], [(S) => S.end === 'landed', 'moon', 5]],
    own: [[(S) => S.phase === 'pad', 'equation', 5], [(S) => S.t > 45, 'light', 1], [(S) => S.t > 100, 'equation', 2], [(S, L) => L.vh > 4000, 'climb', 5], [(S) => S.seen, 'orbits', 1]],
    home: [[() => true, 'home', 1], [(S, L) => !S.on && L.peri < 90000, 'home', 2], [(S, L) => S.k > 0 && L.h < 122000, 'home', 4], [(S, L) => S.k > 0 && L.h < 72000, 'home', 5], [(S) => S.open, 'home', 6]],
    land: [[() => true, 'land', 2], [(S, L) => L.vr < 0 && L.h < 72000, 'land', 3], [(S, L) => !S.on && L.h < 45000, 'land', 4], [(S, L) => L.h < 7000, 'land', 5]],
  };
  function notes(S, L) {
    const N = NOTES[G.ex]; let i = G.at; while (i + 1 < N.length && N[i + 1][0](S, L)) i++; if (i === G.at) return;
    G.at = i; const n = G.o0.note(N[i][1], N[i][2]); set(el.whyt, n.title); el.why.classList.remove('in'); void el.why.offsetWidth; el.why.classList.add('in');
  }
  // the picture and the text of the lesson, over the waiting flight
  function lesson() {
    if (G.at < 0 || !el.list.hidden) return; const [, id, step] = NOTES[G.ex][G.at], n = G.o0.note(id, step), name = id + step; G.read = name; if (G.go && !G.over) G.pause = true; G.keys = {}; G.touch = 0;
    set(el.nk, n.lesson); set(el.nt, n.title); set(el.np, n.text); el.nl.href = n.href; el.pic.textContent = ''; el.pic.style.aspectRatio = n.ratio; el.note.hidden = false; el.note.scrollTop = 0; panel(); el.nx.focus({ preventScroll: true });
    const show = (k) => { if (G.read !== name) return; const svg = n.draw(); if (svg) { el.pic.append(svg); el.pic.style.aspectRatio = ''; } else if (k < 60) setTimeout(() => show(k + 1), 150); else set(el.pic, t('The drawing could not be loaded. Check your connection and reload the page.')); }; show(0);
  }
  // the list of the exercises
  function list() {
    if (!el.list.hidden) return shut(); if (!el.note.hidden) shut(); if (G.go && !G.over) G.pause = true; G.keys = {}; G.touch = 0; el.ol.textContent = '';
    for (const x of G.o0.list) { const li = document.createElement('li'), a = document.createElement('a'), b = document.createElement('b'), s = document.createElement('span'); a.href = x.href; b.textContent = x.done ? '✓' : x.n; s.textContent = x.title; if (x.done) a.className = 'was'; if (x.id === G.ex) a.setAttribute('aria-current', 'true'); a.onclick = (e) => { if (x.id === G.ex) { e.preventDefault(); shut(); } else el.list.hidden = true; }; a.append(b, s); li.append(a); el.ol.append(li); }
    el.list.hidden = false; panel(); (el.ol.querySelector('[aria-current]') || el.lx).focus({ preventScroll: true });
  }
  function shut() { el.note.hidden = el.list.hidden = true; G.read = ''; el.pic.textContent = ''; if (G.go && !G.over) G.pause = false; el.up.setAttribute('aria-expanded', 'false'); panel(); el.view.focus({ preventScroll: true }); }
  const reading = () => !el.note.hidden || !el.list.hidden;
  function card(k) { el.card.hidden = k !== 'end'; el.intro.hidden = k !== 'intro'; el.ui.classList.toggle('still', k === 'intro' || k === 'end'); G.step = ''; }

  // ---------------- sound: only what the air carries. The higher, the quieter, and in space there is nothing to hear.
  let au = null;
  function noises() {
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return null; const ctx = new AC(), n = ctx.sampleRate * 3, b = ctx.createBuffer(1, n, ctx.sampleRate), d = b.getChannelData(0); let q = 0; for (let i = 0; i < n; i++) { q = q * 0.97 + (Math.random() * 2 - 1) * 0.2; d[i] = q; } for (let i = 0; i < 4000; i++) d[n - 4000 + i] = d[n - 4000 + i] * (1 - i / 4000) + d[i] * i / 4000;
    const make = (type, f, at) => { const s = ctx.createBufferSource(), w = ctx.createBiquadFilter(), g = ctx.createGain(); s.buffer = b; s.loop = true; s.loopStart = 4000 / ctx.sampleRate; w.type = type; w.frequency.value = f; g.gain.value = 0; s.connect(w); w.connect(g); g.connect(ctx.destination); s.start(0, at); return g.gain; };
    return { ctx, low: make('lowpass', 160, 0), mid: make('bandpass', 650, 1), wind: make('highpass', 1500, 2) };
  }
  function hear() {
    if (!au) return; const S = G.S, L = A.look(S), on = G.sound && G.go && !G.pause && !G.over && G.run && !document.hidden, air = Math.sqrt(L.air.rho / 1.225), now = au.ctx.currentTime, to = (g, v) => g.setTargetAtTime(on ? v : 0, now, 0.15), near = clamp(150 / (G.dist * G.near), 0.5, 1.6);
    to(au.low, 0.9 * S.thr * air * near); to(au.mid, 0.35 * S.thr * air * near); to(au.wind, 0.12 * clamp(L.q / 30000, 0, 1) + (S.phase === 'pad' ? 0.015 : 0));
  }
  function sound() { G.sound = !G.sound; if (G.sound && !au) au = noises(); if (au) au.ctx.resume(); panel(); }
  function chime(ok) { if (!au || !G.sound) return; (ok ? [523, 659, 784] : [330, 262]).forEach((f, i) => { const o = au.ctx.createOscillator(), g = au.ctx.createGain(), n = au.ctx.currentTime + i * 0.14; o.frequency.value = f; g.gain.setValueAtTime(0.0001, n); g.gain.linearRampToValueAtTime(0.09, n + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, n + 0.5); o.connect(g); g.connect(au.ctx.destination); o.start(n); o.stop(n + 0.55); }); }

  // ---------------- running
  const mid = () => (G.S ? G.ship.aim[G.S.k] + (G.S.open ? 17 : 0) : 28), size = () => (G.ship.size ? G.ship.size : G.ship.key === 'sat' ? 0.24 : Math.max(0.5, G.ship.len / 57));
  const VIEWS = [[0.35, 0.02, 150], [1.25, 0.12, 125], [0.6, 0.9, 170], [2.5, 0.25, 140]];
  function reset(start) { // start: straight into the exercise, without its first card
    G.S = EX[G.ex].begin(); G.S.help = G.help !== false; G.speed = 1; G.smoke = []; G.k = 1; G.v = 0; [G.yaw, G.tip, G.dist] = [VIEWS[0][0], G.ex === 'higher' || G.ex === 'home' || docking() || moon() ? 0.42 : G.ex === 'stage' ? 0.2 : VIEWS[0][1], VIEWS[0][2] * size()]; G.aim = mid(); G.near = 1; G.lead = G.room = G.east = G.sag = 0; G.ring = null; if (moon()) G.yaw = -0.2; G.lift = 0; G.map = null; G.pause = false; G.auto = false; G.shown = false; G.over = ''; G.free = false; G.hand = false; G.ff = false; G.wait = 0; G.res = null; G.rate = {}; G.told = {}; G.at = -1; if (el.note) { el.note.hidden = el.list.hidden = true; G.read = ''; el.pic.textContent = ''; } G.step = ''; SUN = moon() ? NOON : sunFor(G.S, { higher: 78, home: 108, dock: 72 }[G.ex]); if (el.toast) el.toast.classList.remove('in'); G.keys = {}; G.touch = 0; G.arm = G.S.phase === 'pad' ? 0 : 1; G.go = !!start;
    const L = A.look(G.S); G.org = back() ? L.up - A.OMP * G.S.t : 0; G.low = false; if (cv) cv.classList.remove('cut'); if (back() || docking() || moon()) { G.path = [[moon() ? M0.along(G.S) / 1000 : docking() ? -B0.gap(G.S, L) / 1000 : 0, L.h / 1000]]; if (el.card) { card(start ? '' : 'intro'); panel(); } return; } G.path = G.S.phase === 'pad' ? [[0, 0]] : []; if (G.ex === 'stage') { const q = A.start(); for (let i = 0; q.t < G.S.t; i++) { A.pilot(q); A.step(q); if (i % 240 === 0) { const l = A.look(q); G.path.push([R * A.wrap(l.up - A.OMP * q.t), l.h / 1000]); } } } G.path.push([R * A.wrap(L.up - A.OMP * G.S.t), L.h / 1000]);
    if (el.card) { card(start ? '' : 'intro'); panel(); }
  }
  const near = () => { if (innerHeight < 500) el.view.scrollIntoView({ block: 'center' }); }; // a phone held sideways: the whole game on the screen
  function begin(show) { reset(true); if (show) { G.auto = G.shown = true; } panel(); el.view.focus({ preventScroll: true }); near(); }
  function press() { if (reading()) return; if (!el.intro.hidden) return begin(); if (!G.go || G.over || G.auto || G.wait) return; if (G.pause) return pause(); const n = by().next(G.S); if (n) by().act[n](G.S); G.ff = moon() && n === 'engine'; G.speed = 1; panel(); }
  function skip() { if (!G.go || G.auto || G.pause) return; G.ff = !G.ff && !!ahead(G.S, A.look(G.S)); panel(); }
  const view = () => { G.v = ((G.v || 0) + 1) % 4; [G.yaw, G.tip, G.dist] = VIEWS[G.v]; G.dist *= size(); G.hand = G.v > 0; };
  const pause = () => { if (reading()) return shut(); if (G.go && !G.over && !G.wait) { G.pause = !G.pause; G.keys = {}; panel(); if (G.pause) el.resume.focus({ preventScroll: true }); else el.view.focus({ preventScroll: true }); } };
  // with help on, the computer keeps the nose on the mark while time runs ahead
  const hold = (S) => { const L = A.look(S); S.cmd.turn = clamp(A.wrap(by().mark(S, L) - L.tilt) / 0.05, -1, 1); };
  function move(dt) {
    const S = G.S; if (G.want) { const e = 1 - Math.exp(-dt * 3); G.shift += (G.want[0] - G.shift) * e; G.fit += (G.want[1] - G.fit) * e; } if (S.phase === 'pad') smoke(dt); if (!G.go && !G.still && !G.hand) G.yaw += dt * 0.025; if (!G.go || G.pause || G.over) return;
    if (G.wait) { G.wait = Math.max(0.005, G.wait - dt); if (S.phase === 'end') return look(); }
    const L0 = A.look(S), hand = G.wait ? 0 : clamp((G.keys.right ? 1 : 0) - (G.keys.left ? 1 : 0) + G.touch + (G.pad || 0), -1, 1); if (!G.auto) S.cmd.turn = hand; if (hand && !(S.phase === 'up' && S.help && S.t > S.t1 + 14)) G.ff = false;
    if (docking() || moon()) { S.cmd.lift = G.auto ? S.cmd.lift : G.wait ? 0 : clamp((G.keys.up ? 1 : 0) - (G.keys.down ? 1 : 0) + (G.lift || 0) + (G.pady || 0), -1, 1); if (hand || (S.cmd.lift && !G.auto)) G.ff = false; }
    const was0 = S.part, a = G.ff || G.auto ? ahead(S, L0) : null; let w = 1; if (a && a[1] > 0.2) w = Math.min(a[0], 1 + a[1] * 2); else if (G.ff) { G.ff = false; if (au && G.sound) chime(true); } G.speed = w += 0; const t0 = S.t + S.count, was = [S.prop[S.k], L0.peri, L0.apo, S.k];
    if (G.ex === 'home' && !G.low && L0.h < 135000) { G.low = true; G.org = L0.up - A.OMP * S.t; G.path = [[0, L0.h / 1000]]; }
    G.k = A.advance(S, dt, w, G.wait ? null : G.auto ? demo[G.ex] || A.pilot : w > 1.5 && S.help && S.on && (S.phase === 'push' || G.ex === 'home') && G.ex !== 'higher' ? hold : null); const ft = S.t + S.count - t0; if (was0 !== S.part && cv && !S.world) { cv.classList.remove('cut'); void cv.offsetWidth; cv.classList.add('cut'); } if (G.auto && S.seen && !back() && !docking() && !moon() && G.ex !== 'higher') { G.auto = false; S.cmd.turn = 0; }
    if (S.phase !== 'pad') smoke(Math.min(ft, 1)); if (S.count || S.t) G.arm += (1 - G.arm) * (1 - Math.exp(-dt * 1.6)); const L = A.look(S);
    if (ft > 0 && was[3] === S.k) { const e = G.rate.fuel === undefined || !S.on ? 1 : 0.15, f = (k, v) => { G.rate[k] = (G.rate[k] || 0) + (v / ft - (G.rate[k] || 0)) * e; }; f('fuel', was[0] - S.prop[S.k]); f('peri', L.peri - was[1]); f('apo', L.apo - was[2]); } else if (was[3] !== S.k) G.rate = {};
    if (docking()) { const z = G.path[G.path.length - 1], x = -B0.gap(S, L) / 1000; if (S.part === 'meet' && Math.hypot(x - z[0], (L.h / 1000 - z[1]) * 4) > 1) G.path.push([x, L.h / 1000]); }
    const d = R * A.wrap(L.up - A.OMP * S.t - G.org), z = G.path[G.path.length - 1]; if (moon() && S.part !== 'hand') { const x = M0.along(S) / 1000; if (Math.hypot(x - z[0], (L.h / 1000 - z[1]) * 10) > 4) G.path.push([x, L.h / 1000]); } if (!docking() && !moon() && (!S.seen || G.low) && (!back() || G.low || G.ex === 'land') && Math.hypot(d - z[0], L.h / 1000 - z[1]) > (G.ex === 'land' ? 0.3 : 1.5)) G.path.push([d, L.h / 1000]);
    const ease = 1 - Math.exp(-dt * 0.8); G.aim += (mid() - G.aim) * ease; G.near += ((S.open ? 4.2 : G.ex === 'land' ? (L.h < 1500 ? 1.15 : 0.9) : S.k && S.t - S.sepT > 8 ? 0.55 : 1) - G.near) * ease; direct(S, L, dt); news(S, L); look();
  }
  // a game controller: left stick or cross steers, A presses the button, B changes the view, X the time, Start pauses
  let held = {};
  function controller() {
    let g = null; try { for (const x of (navigator.getGamepads && navigator.getGamepads()) || []) if (x && x.connected && x.axes.length > 1) { g = x; break; } } catch (e) { g = null; } if (!g) { G.pad = G.pady = 0; return; }
    const x = g.axes[0], b = (i) => !!(g.buttons[i] && g.buttons[i].pressed); G.pad = (Math.abs(x) > 0.18 ? x : 0) + (b(15) ? 1 : 0) - (b(14) ? 1 : 0); const y = g.axes[1]; G.pady = (Math.abs(y) > 0.18 ? -y : 0) + (b(12) ? 1 : 0) - (b(13) ? 1 : 0);
    for (const [i, f] of [[0, () => (el.card.hidden ? press() : el.again.click())], [1, view], [2, skip], [9, pause]]) { if (b(i) && !held[i]) f(); held[i] = b(i); }
  }
  function tick(now) {
    if (!G.run) return; requestAnimationFrame(tick); const raw = now - last, dt = clamp(raw / 1000, 0, 0.1); last = now; if (!gl || gl.isContextLost()) return; G.time += dt;
    controller(); move(dt); draw(); if ((G.n = (G.n || 0) + 1) % 4 === 0) { panel(); hear(); }
    if (raw < 200) { G.frames.push(raw); if (G.frames.length > 600) G.frames.shift(); G.ms += (raw - G.ms) * 0.05; G.slow = G.ms > 24 ? G.slow + dt : 0; if (G.slow > 1.5 && G.q < LEVELS.length - 1 && !G.fix) { G.q++; G.slow = 0; G.ms = 16; } }
  }
  // full screen; where the browser has none for a page part (iPhone), the game covers the page instead
  const isFull = () => document.fullscreenElement === root || document.webkitFullscreenElement === root, full = () => root && (isFull() || root.classList.contains('max'));
  const cover = (on) => { root.classList.toggle('max', on); document.documentElement.style.overflow = on ? 'hidden' : ''; };
  function fullscreen() { const ask = root.requestFullscreen || root.webkitRequestFullscreen; if (isFull()) (document.exitFullscreen || document.webkitExitFullscreen).call(document); else if (root.classList.contains('max')) cover(false); else if (ask) { const q = ask.call(root); if (q && q.catch) q.catch(() => { cover(true); panel(); }); } else cover(true); panel(); }

  let root = null;
  const CSS = /*CSS*/'';
  const ICON = { list: 'M4 6h2M10 6h10M4 12h2M10 12h10M4 18h2M10 18h10', menu: 'M8 5v14M16 5v14', view: 'M4 8h3l2-3h6l2 3h3v11H4zM12 16.500a3.500 3.500 0 1 0 0-7 3.500 3.500 0 0 0 0 7z', mute: 'M4 9.500v5h3.500L12 18.500v-13L7.500 9.500zM16 9.500l5 5M21 9.500l-5 5', loud: 'M4 9.500v5h3.500L12 18.500v-13L7.500 9.500zM15.500 9a4.500 4.500 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11', big: 'M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5', small: 'M9 4v5H4M20 9h-5V4M15 20v-5h5M4 15h5v5', ff: 'M4 6l7 6-7 6zM13 6l7 6-7 6z', left: 'M15 5l-8 7 8 7', right: 'M9 5l8 7-8 7', up: 'M5 15l7-8 7 8', down: 'M5 9l7 8 7-8' };
  function page() {
    root = document.createElement('div'); root.className = 'rkg'; const x = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;'), ic = (k, c = '') => `<svg viewBox="0 0 24 24" aria-hidden="true"${c && ` class="${c}"`}><path d="${ICON[k]}"/></svg>`, row = (l, v, r, k, c = '') => `<div class="v ${k}"><span class="k"${typeof l === 'string' ? '>' + x(l) : ` data-e="${l[0]}">`}</span><b data-e="${v}"></b><div class="line${c}"><i data-e="${r}"></i></div></div>`;
    root.innerHTML = `<style>${CSS}</style><canvas class="view" tabindex="0" data-e="view" aria-label="${x(t('The rocket, the Earth and the sky. Turn the view with a finger or the mouse.'))}"></canvas><canvas class="hud" data-e="hud" aria-hidden="true"></canvas><div class="ui" data-e="ui">
<div class="tl"><button class="up" data-e="up" aria-expanded="false" aria-label="${x(t('Exercises'))}">${ic('list')}<span><small data-e="nr"></small><span data-e="name"></span></span></button><canvas class="map box" data-e="map" role="img" aria-label="${x(t('Map of the flight'))}" hidden></canvas><button class="why" data-e="why" hidden><small>${x(t('Why?'))}</small><span data-e="whyt"></span></button></div>
<div class="head" data-e="head"><ol class="stp" data-e="steps"></ol><p class="tell" data-e="say" role="status"></p><div class="toast" data-e="toast" role="status"></div></div><div class="big" data-e="big" aria-hidden="true"></div>
<div class="icons"><button data-e="sound">${ic('mute', 'a')}${ic('loud', 'b')}</button><button data-e="viewb" aria-label="${x(t('View'))}" title="${x(t('View'))}">${ic('view')}</button><button data-e="full">${ic('big', 'a')}${ic('small', 'b')}</button><button data-e="menu" class="mn" aria-label="${x(t('Pause'))}" title="${x(t('Pause'))}">${ic('menu')}</button></div>
<div class="dash" data-e="bar"><button class="tilt" data-e="left" aria-label="${x(t('Tilt left'))}">${ic('left')}</button><section class="ins" aria-label="${x(t('Instruments'))}"><div class="v time"><span class="k">${x(t('Time'))}</span><b data-e="time"></b></div>${row(['hl'], 'hv', 'hb', 'h')}${row(['sl'], 'vv', 'vb', 's')}${row(['tl'], 'tv', 'tb', 'th', ' o')}${row(['fl'], 'fv', 'fb', 'f', ' y')}</section>
<div class="act"><div class="do"><button class="ff" data-e="ff">${ic('ff')}<span data-e="fft"></span></button><button class="go" data-e="go"></button><span class="auto" data-e="auto" role="status"></span><button class="tilt" data-e="lup" aria-label="${x(t('Up'))}" hidden>${ic('up')}</button><button class="tilt" data-e="ldn" aria-label="${x(t('Down'))}" hidden>${ic('down')}</button><button data-e="mine">${x(t('Let me fly'))}</button></div><button class="tilt r" data-e="right" aria-label="${x(t('Tilt right'))}">${ic('right')}</button></div></div>
<section class="card box first" data-e="intro" hidden><p class="no" data-e="no"></p><h2 data-e="it"></h2><p data-e="ip"></p><p class="how" data-e="ih"></p><div><button class="go2" data-e="start"></button><button data-e="demo"></button></div></section>
<section class="card box mid" data-e="pcard" role="dialog" aria-label="${x(t('Pause'))}" hidden><h2>${x(t('Pause'))}</h2><div class="stack"><button class="go2" data-e="resume">${x(t('Go on'))}</button><button data-e="restart">${x(t('Start again'))}</button><button data-e="show">${x(t('Show me'))}</button><button data-e="help"><span data-e="helpt"></span></button></div><p class="how" data-e="ph"></p></section>
<section class="card box last" data-e="card" role="alert" hidden><h2 data-e="ct"></h2><p data-e="cp"></p><div><button data-e="again"></button><button data-e="on"></button><button data-e="cw">${x(t('Why?'))}</button></div></section>
<section class="card box note" data-e="note" role="dialog" aria-label="${x(t('Lesson'))}" hidden><div class="shot" data-e="pic"></div><p class="no" data-e="nk"></p><h2 data-e="nt"></h2><p data-e="np"></p><div><button class="go2" data-e="nx">${x(t('Back to the flight'))}</button><a data-e="nl">${x(t('The whole lesson'))}</a></div></section>
<section class="card box list" data-e="list" role="dialog" aria-label="${x(t('Exercises'))}" hidden><h2>${x(t('Exercises'))}</h2><ol data-e="ol"></ol><div><button data-e="lx">${x(t('Close'))}</button></div></section>
<section class="card box mid" data-e="none" hidden><h2>${x(t('No 3D here'))}</h2><p>${x(t('This browser cannot draw in 3D, and the launch needs that.'))}</p></section></div>`;
    for (const e of root.querySelectorAll('[data-e]')) el[e.dataset.e] = e; cv = el.view; el.start.textContent = t('Start'); el.demo.textContent = t('Show me');
    cv.addEventListener('webglcontextlost', (e) => { e.preventDefault(); G.pause = true; }); cv.addEventListener('webglcontextrestored', () => { setup(); });
    const K = { ArrowLeft: 'left', ArrowRight: 'right', a: 'left', d: 'right', ArrowUp: 'up', ArrowDown: 'down', w: 'up', s: 'down' };
    addEventListener('keydown', (e) => {
      if (!G.run || e.metaKey || e.ctrlKey || e.altKey || (e.target.matches && e.target.matches('input,select,textarea'))) return; const k = K[e.key], c = e.key.toLowerCase();
      if (reading()) { if (e.key === 'Escape' || (c === 'i' && !e.repeat)) { shut(); e.preventDefault(); } return; }
      if (k && G.go && (k === 'left' || k === 'right' || four())) { G.keys[k] = true; e.preventDefault(); } else if (e.repeat) return; else if (e.key === ' ' && !(e.target.closest && e.target.closest('button,a'))) { if (el.card.hidden) press(); else (el.link || el.again).click(); e.preventDefault(); } else if (c === 't') skip(); else if (c === 'p') pause(); else if (c === 'v') view(); else if (c === 'f') fullscreen(); else if (c === 'm') sound(); else if (c === 'i') { if (!el.why.hidden || !el.cw.hidden) lesson(); } else if (e.key === 'Escape') { if (root.classList.contains('max')) fullscreen(); else pause(); }
    });
    addEventListener('keyup', (e) => { const k = K[e.key]; if (k) G.keys[k] = false; }); addEventListener('blur', () => { G.keys = {}; G.touch = G.lift = 0; }); document.addEventListener('visibilitychange', () => { if (document.hidden && G.run && G.go && G.S.phase !== 'pad' && !G.over && !G.wait) { G.pause = true; panel(); } if (au && document.hidden) au.ctx.suspend(); else if (au && G.sound) au.ctx.resume(); });
    for (const ev of ['fullscreenchange', 'webkitfullscreenchange']) document.addEventListener(ev, () => { if (G.S) panel(); });
    for (const [e, d] of [[el.left, -1], [el.right, 1]]) hold2(e, 'touch', d); for (const [e, d] of [[el.lup, 1], [el.ldn, -1]]) hold2(e, 'lift', d); function hold2(e, G_, d) { e.addEventListener('pointerdown', (ev) => { G[G_] = d; e.setPointerCapture(ev.pointerId); ev.preventDefault(); }); for (const k of ['pointerup', 'pointercancel', 'lostpointercapture']) e.addEventListener(k, () => { if (G[G_] === d) G[G_] = 0; }); e.addEventListener('contextmenu', (ev) => ev.preventDefault()); e.addEventListener('keydown', (ev) => { if (ev.key === ' ' || ev.key === 'Enter') { G[G_] = d; ev.preventDefault(); ev.stopPropagation(); } }); e.addEventListener('keyup', () => { if (G[G_] === d) G[G_] = 0; }); e.addEventListener('blur', () => { if (G[G_] === d) G[G_] = 0; }); }
    const off0 = (f) => () => { f(); cv.focus({ preventScroll: true }); }; // after a click the keys belong to the flight again
    el.why.onclick = el.cw.onclick = lesson; el.nx.onclick = el.lx.onclick = shut; el.up.onclick = list; el.go.onclick = off0(press); el.ff.onclick = off0(skip); el.menu.onclick = pause; el.resume.onclick = pause; el.viewb.onclick = off0(view); el.sound.onclick = off0(sound); el.full.onclick = off0(fullscreen); el.help.onclick = () => { G.help = G.S.help = !G.S.help; panel(); }; el.restart.onclick = () => begin(); el.start.onclick = () => begin(); el.demo.onclick = () => begin(true); el.again.onclick = () => begin(); el.on.onclick = off0(() => { card(''); G.over = ''; G.wait = 0; G.free = true; panel(); });
    el.mine.onclick = off0(() => { G.auto = false; G.shown = false; G.S.cmd.turn = 0; panel(); }); el.show.onclick = off0(() => { G.pause = false; G.auto = G.shown = G.S.help = true; panel(); });
    el.map.onclick = () => { G.map = G.map === null ? !(G.S.seen || A.look(G.S).peri > 0) : !G.map; panel(); };
    const P2 = new Map(); let pinch = 0; cv.addEventListener('pointerdown', (e) => { P2.set(e.pointerId, [e.clientX, e.clientY]); cv.setPointerCapture(e.pointerId); pinch = 0; }); const off = (e) => { P2.delete(e.pointerId); pinch = 0; }; cv.addEventListener('pointerup', off); cv.addEventListener('pointercancel', off);
    const zoom = (k) => { G.dist = clamp(G.dist * k, 45 * size(), 1200); };
    cv.addEventListener('pointermove', (e) => { const p = P2.get(e.pointerId); if (!p || (e.pointerType === 'touch' && !root.classList.contains('play') && !G.free)) return; const dx = e.clientX - p[0], dy = e.clientY - p[1]; P2.set(e.pointerId, [e.clientX, e.clientY]); if (P2.size > 1) { const [a, b] = [...P2.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch) zoom(pinch / d); pinch = d; } else { G.hand = true; G.yaw -= dx * 0.006; G.tip = clamp(G.tip + dy * 0.005, -1.4, 1.5); } });
    cv.addEventListener('wheel', (e) => { if (!root.classList.contains('play') && !full()) return; zoom(Math.exp(e.deltaY * 0.0012)); e.preventDefault(); }, { passive: false });
  }
  // Show an exercise inside host. o: ex, title, text, design (for the builder's rocket: o, look), next and change ([address, text]), done(ex)
  function open(host, o) {
    if (!root) page(); if (root.parentNode !== host) host.append(root); G.o0 = o; const key = o.ex + (o.look ? o.look.key : ''); if (G.key === key && G.run) return; G.key = key; G.ex = o.ex; G.free = false; G.o = o.design; G.R = o.ex === 'own' ? (o.look ? PHYS.build(o.design) : PHYS.ROCKET) : null;
    const ship = o.ex === 'home' ? capsule() : o.ex === 'dock' ? visitor() : o.ex === 'moon' ? lem() : o.ex === 'land' ? stage1() : o.ex === 'higher' ? alone() : o.look ? built(G.R, o.look) : G.mine || (G.mine = ours()); G.ship = ship; if (gl) { load(); if (ship.key === 'lem') lunar(); } reset(false); G.still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    set(el.it, o.title); set(el.ip, o.text); set(el.name, o.title); set(el.no, o.no || ''); set(el.nr, o.no || ''); G.placed = false; const steer = !['lift', 'stage', 'higher', 'dock'].includes(o.ex), touch = matchMedia('(pointer: coarse)').matches; set(el.ph, o.ex === 'moon' ? t('With help on, the computer keeps the speed of the fall that you choose, and stops small drifts.') : t('With help on, the green gate shows where the nose should point.')); set(el.ih, o.ex === 'lift' ? '' : o.ex === 'moon' ? (touch ? t('First the orange button. Then the arrows: left and right tilt the lander, up means sink slower, down means sink faster.') : t('First the space bar. Then the arrow keys: ← and → tilt the lander, ↑ means sink slower, ↓ means sink faster.')) : o.ex === 'dock' ? (touch ? t('First the orange button, twice. Then the arrows: forwards, brake, up and down.') : t('First the space bar, twice. Then the arrow keys: → forwards, ← brake, ↑ up, ↓ down.')) : o.ex === 'land' ? t('With help on, the fins steer by themselves. You only start and stop the engines.') : steer || o.ex === 'stage' ? (touch ? t('Tilt with the two arrows. The orange button does the rest.') : t('Tilt with the arrow keys ← and →. The space bar presses the orange button.')) : t('The nose already points the right way. You only start and stop the engine.')); el.ih.hidden = o.ex === 'lift';
    if (!gl && !setup()) { el.none.hidden = false; el.intro.hidden = true; return; } last = performance.now(); if (!G.run) { G.run = true; requestAnimationFrame(tick); } setTimeout(near, 60);
  }
  function close() { G.run = false; G.key = ''; if (root) { if (isFull() && document.exitFullscreen) document.exitFullscreen(); cover(false); root.remove(); } if (au) au.ctx.suspend(); }
  // for tests and measuring: fly on by itself to a moment, and time the picture with the graphics chip made to finish each one
  function fly(to) { G.go = true; card(''); while (G.S.t < to && G.S.phase !== 'end' && !G.S.seen) { A.pilot(G.S); A.step(G.S); if (G.path.length < 3000 && G.S.t % 1 < A.DT) { const L = A.look(G.S); G.path.push([R * A.wrap(L.up - A.OMP * G.S.t), L.h / 1000]); } } G.S.old = null; G.S.cmd.turn = 0; G.arm = 1; G.aim = mid(); G.near = G.S.k && G.S.t - G.S.sepT > 8 ? 0.55 : 1; G.told = { off: 1, mach: 1, space: 1, fair: 1, drop1: 1 }; return G.S.t; }
  function probe(n = 40) { const px = new Uint8Array(4), done = () => gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); draw(); done(); const q = performance.now(); for (let i = 0; i < n; i++) { G.time += 0.01; draw(); done(); } return { ms: +((performance.now() - q) / n).toFixed(2), w: cv.width, h: cv.height }; }
  return { back: B0, open, close, G, EX, demo, NOTES, lesson, shut, list, verdict, coach, built, alone, fly, probe, scene, matrix, rel, LEVELS, el, reset, move, steps, ahead, capsule, visitor, port, moon: M0, lem };
})();
