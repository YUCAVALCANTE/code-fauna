/* Code Fauna · o planeta das trilhas.
   Cada trilha é um continente de um globo 3D e cada jogo é um bicho que mora nele.
   Tudo o que aparece (nomes, links, figuras, textos) é lido da lista que ferramentas/gerar_pagina.py escreve
   dentro de #planeta: jogo novo entra sozinho. Sem JavaScript, sem WebGL, com economia de dados ou no botão
   "Ver em lista", a mesma lista aparece inteira, sem o globo.
   O three.js (js/vendor/three.min.js) só é baixado quando a pessoa chega perto da seção. */
(()=>{
const palco=document.getElementById('planeta');if(!palco)return;
const calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
const temGL=(()=>{try{const g=document.createElement('canvas').getContext('webgl');if(!g)return false;const x=g.getExtension('WEBGL_lose_context');if(x)x.loseContext();return true}catch(e){return false}})();
if(!temGL)return;
const ingles=()=>document.documentElement.lang==='en';
/* elemento que o botão PT/EN da página também traduz */
const cria=(tag,classe,pt,en,aria)=>{const e=document.createElement(tag);if(classe)e.className=classe;if(tag==='button')e.type='button';if(pt)rotula(e,pt,en,aria);return e};
const rotula=(e,pt,en,aria)=>{const k=aria?'aria-':'';e.setAttribute('data-'+k+'pt',pt);e.setAttribute('data-'+k+'en',en);const v=ingles()?en:pt;if(aria)e.setAttribute('aria-label',v);else e.textContent=v};
const T=[...palco.querySelectorAll('.track')].map(li=>({li,n:li.id.slice(-2),pt:li.dataset.curtoPt,en:li.dataset.curtoEn,h3:li.querySelector('h3'),ul:li.querySelector('.tr-jogos'),mais:li.querySelector('details'),
 jogos:[...li.querySelectorAll('.tr-jogos a')].map(a=>({a,nome:a.querySelector('b').textContent,src:a.querySelector('img').getAttribute('src'),ic:a.querySelector('img').hasAttribute('data-icone')}))}));
/* cores do chão de cada continente: claro e escuro */
const COR={ '01':['#7d6bd1','#5a4ab0'],'02':['#6fbd6a','#4d9d5b'],'03':['#edb955','#d9983f'],'04':['#f5dca0','#e8c47f'],'05':['#2fa884','#1d8570'],'06':['#d9728c','#b35283'],'07':['#d9bfd0','#b99bbd'],'08':['#f09a3e','#d8742c'],'09':['#8fdc8a','#5fc27f'],'10':['#c3d98a','#93bf78']};
const rnd=s=>{s=s*7919+13|0;return()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const mix=(a,b,t)=>{const p=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),A=p(a),B=p(b);return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*t).toString(16).padStart(2,'0')).join('')};

/* ---------- controles ---------- */
const painel=palco.querySelector('.pl-painel'),capa=palco.querySelector('.pl-capa');
const tela3d=cria('canvas');tela3d.setAttribute('aria-hidden','true');
const camada=cria('div','pl-rotulos');camada.setAttribute('aria-hidden','true');
const nav=cria('nav','pl-abas','Trilhas do planeta','Planet tracks',true);
const dica=cria('p','pl-dica','Arraste para girar, toque num continente','Drag to spin, tap a continent');dica.setAttribute('aria-hidden','true');
const aviso=cria('p','pl-aviso');aviso.setAttribute('role','status');
const botoes=cria('div','pl-botoes');
const volta=cria('button','pl-bt pl-volta','Ver o planeta inteiro','See the whole planet');volta.hidden=true;
const pausa=cria('button','pl-bt pl-pausa','Pausar','Pause');pausa.hidden=calmo;
const troca=cria('button','pl-bt pl-troca','Ver em lista','See as a list');
botoes.append(volta,pausa,troca);
const etiqueta=(t,i,classe)=>{const b=cria('button',classe),n=cria('i'),s=cria('span','',t.pt,t.en);b.style.setProperty('--c',mix(COR[t.n][0],'#ffffff',.15));n.textContent=i+1;b.append(n,s);b.addEventListener('click',()=>vai(i));return b};
const abas=T.map((t,i)=>{const b=etiqueta(t,i,'');nav.append(b);return b});
const rotulos=T.map((t,i)=>{const b=etiqueta(t,i,'pl-rot some');b.tabIndex=-1;camada.append(b);return b});
/* bordas em pixels: o verde da página se desfaz no azul do espaço, como nas outras seções */
const borda=()=>{const c=cria('canvas','pl-borda'),g=c.getContext('2d'),r=rnd(12);c.setAttribute('aria-hidden','true');c.width=480;c.height=8;g.fillStyle=getComputedStyle(palco.parentElement).backgroundColor;for(let y=0;y<8;y++)for(let x=0;x<480;x++)if(r()>(y+.6)/8)g.fillRect(x,y,1,1);return c};
const emcima=borda(),embaixo=borda();embaixo.classList.add('fim');
palco.prepend(tela3d,emcima,embaixo,camada,botoes,nav);palco.append(dica,aviso);

let foco=-1,vivo=false,cena3d=null,parado=calmo,altura=100;
const modo=v=>{vivo=v;palco.classList.toggle('vivo',v);nav.hidden=volta.hidden=!v;pausa.hidden=!v||calmo;dica.hidden=!v;
 rotula(troca,v?'Ver em lista':'Ver o planeta',v?'See as a list':'See the planet');pinta();if(cena3d)cena3d.liga()};
/* mostra no painel só a trilha escolhida, sempre com todos os jogos à vista */
const pinta=()=>{const t=T[foco];palco.classList.toggle('foco',vivo&&!!t);volta.hidden=!vivo||!t;
 T.forEach((x,i)=>{x.li.classList.toggle('on',i===foco);x.li.classList.remove('denso','semtexto');if(vivo)x.mais.open=false});
 abas.forEach((b,i)=>i===foco?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current'));
 if(!vivo)return;const b=abas[Math.max(0,foco)];nav.scrollTo({left:b.offsetLeft-nav.clientWidth/2+b.clientWidth/2,behavior:calmo?'auto':'smooth'});
 if(!t)return;const passa=()=>palco.clientWidth>700&&t.ul.scrollHeight>t.ul.clientHeight+1;
 t.ul.style.setProperty('--col',t.jogos.length>4&&t.jogos.every(j=>j.nome.length<16)?3:2);
 if(passa())t.li.classList.add('denso');if(passa())t.li.classList.add('semtexto');altura=t.ul.offsetHeight;palco.style.setProperty('--veu',t.h3.getBoundingClientRect().bottom-palco.getBoundingClientRect().top+'px')};
const vai=(i,ja)=>{const mudou=i!==foco;foco=i;pinta();if(cena3d)cena3d.mira(ja);if(mudou&&vivo)aviso.textContent=i<0?capa.querySelector('h3').textContent:T[i].h3.textContent+'. '+T[i].li.querySelector('.tr-n').textContent};
volta.addEventListener('click',()=>{const i=foco;vai(-1);abas[i].focus({preventScroll:true})});
pausa.addEventListener('click',()=>{parado=!parado;pausa.classList.toggle('parada',parado);rotula(pausa,parado?'Animar':'Pausar',parado?'Play':'Pause')});
troca.addEventListener('click',()=>{modo(!vivo);if(vivo)chega();palco.scrollIntoView({block:'start'})});
palco.addEventListener('keydown',e=>{if(e.key==='Escape'&&vivo&&foco>=0){const t=T[foco];if(t.mais.open){t.mais.open=false;t.mais.firstElementChild.focus()}else volta.click()}});
T.forEach(t=>t.mais.addEventListener('toggle',()=>{const a=t.mais.open;t.li.classList.toggle('lendo',a);if(vivo&&t===T[foco])altura=a?Math.min(185,t.mais.lastElementChild.offsetHeight):t.ul.offsetHeight}));
/* #trilha-04 no endereço ou num atalho da página pousa no continente */
let chegando=true;
const doEndereco=()=>{const m=/^#trilha-(\d\d)$/.exec(location.hash),i=m?T.findIndex(t=>t.n===m[1]):-1;if(i<0||!vivo)return;vai(i);palco.scrollIntoView({block:'start',behavior:chegando?'instant':'auto'})};
addEventListener('hashchange',doEndereco);
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href^="#trilha-"]');if(a&&vivo&&a.hash===location.hash){e.preventDefault();doEndereco()}});

/* ---------- o globo ---------- */
function monta(){
const V3=THREE.Vector3;let W=palco.clientWidth,H=palco.clientHeight,cel=W<700;
const R=10,cena=new THREE.Scene(),cam=new THREE.PerspectiveCamera(34,1,.5,200),ren=new THREE.WebGLRenderer({canvas:tela3d,antialias:true,alpha:true});ren.setPixelRatio(Math.min(devicePixelRatio||1,cel?1.75:2));
const mundo=new THREE.Group();cena.add(mundo);cena.add(new THREE.HemisphereLight(0xe8f4ff,0x35506a,.72));const sol=new THREE.DirectionalLight(0xfff0d0,.78);sol.position.set(-14,18,16);cena.add(sol);
/* dez centros bem espalhados, cinco em cada metade do globo */
const C=[];const dir=(la,lo)=>new V3(Math.cos(la)*Math.sin(lo),Math.sin(la),Math.cos(la)*Math.cos(lo));
T.forEach((t,i)=>C.push(dir((i%2?-1:1)*.46,i*Math.PI/5)));
const RAIO=T.map(t=>.365+Math.min(9,t.jogos.length)*.0085);
const base=C.map(c=>{const L=new V3(0,1,0).cross(c).normalize();return{L,N:c.clone().cross(L).normalize()}});
/* ponto sobre o continente i: x para o leste e y para o norte, em radianos */
const ponto=(i,x,y)=>{const{L,N}=base[i],d=Math.hypot(x,y)||1e-6;return C[i].clone().multiplyScalar(Math.cos(d)).addScaledVector(L,Math.sin(d)*x/d).addScaledVector(N,Math.sin(d)*y/d).normalize()};
const ruido=(p,s)=>Math.sin(p.x*7.1+s)*Math.sin(p.y*8.3+s*2)*Math.sin(p.z*6.7-s)+.5*Math.sin(p.x*15+p.y*12+s)*Math.sin(p.z*17-s);
/* a que continente um ponto pertence e quão longe da costa ele está */
const terra=d=>{let m=-9,k=0;for(let i=0;i<C.length;i++){const x=d.dot(C[i]);if(x<.6)continue;const a=RAIO[i]-Math.acos(Math.min(1,x))+(-ruido(d,i+1)*.055);if(a>m){m=a;k=i}}return[m,k]};
const alturaT=m=>m<=0?0:Math.min(.42,.14+m*3.4);
{const g=new THREE.IcosahedronGeometry(1,cel?36:62),p=g.attributes.position,cor=new Float32Array(p.count*3),c=new THREE.Color(),r=rnd(3),cent=new V3(),a=[new V3(),new V3(),new V3()],feito=new Map();
 /* os vértices se repetem em até seis triângulos: cada altura é calculada uma vez */
 const alto=d=>{const q=Math.round(d.x*5e3)*1e9+Math.round(d.y*5e3)*2e4+Math.round(d.z*5e3);let h=feito.get(q);if(h===undefined){const mm=terra(d)[0];h=R+(mm>0?alturaT(mm)+ruido(d,4)*.05:-.05+ruido(d,2)*.05);feito.set(q,h)}return h};
 for(let i=0;i<p.count;i+=3){for(let k=0;k<3;k++)a[k].fromBufferAttribute(p,i+k).normalize();cent.copy(a[0]).add(a[1]).add(a[2]).normalize();const[m,k]=terra(cent),q=T[k].n;
  if(m>0)c.set(m<.03?'#f3dfae':mix(COR[q][0],COR[q][1],Math.max(0,Math.min(1,.5+ruido(cent,9)*1.1))));else c.set(m>-.055?'#6fd0d2':m>-.12?'#38a3bd':'#2b86ab');const l=1+(r()-.5)*.07;
  for(let j=0;j<3;j++){const d=a[j];d.multiplyScalar(alto(d));p.setXYZ(i+j,d.x,d.y,d.z);cor[(i+j)*3]=c.r*l;cor[(i+j)*3+1]=c.g*l;cor[(i+j)*3+2]=c.b*l}}
 g.setAttribute('color',new THREE.BufferAttribute(cor,3));g.computeVertexNormals();mundo.add(new THREE.Mesh(g,new THREE.MeshLambertMaterial({vertexColors:true,flatShading:true})))}
/* todas as peças de cenário viram uma única malha */
const PV=[],PC=[],PN=[],mt=new THREE.Matrix4(),col=new THREE.Color();
const junta=(geo,cor,M)=>{geo=geo.index?geo.toNonIndexed():geo;const p=geo.attributes.position,v=new V3(),t=[];col.set(cor);for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(M);PV.push(v.x,v.y,v.z);PC.push(col.r,col.g,col.b)}};
const G={cone:(r,h,s=6)=>new THREE.ConeGeometry(r,h,s),cil:(a,b,h,s=7)=>new THREE.CylinderGeometry(a,b,h,s),cx:(a,b,c)=>new THREE.BoxGeometry(a,b,c),bola:(r,d=1)=>new THREE.IcosahedronGeometry(r,d),meia:(r)=>new THREE.SphereGeometry(r,10,5,0,6.3,0,1.57)};
const planta=(i,x,y,giro,esc,f)=>{const n=ponto(i,x,y),[m]=terra(n);if(m<.02)return;const base2=new THREE.Matrix4(),q=new THREE.Quaternion().setFromUnitVectors(new V3(0,1,0),n).multiply(new THREE.Quaternion().setFromAxisAngle(new V3(0,1,0),giro));base2.compose(n.clone().multiplyScalar(R+alturaT(m)-.03),q,new V3(esc,esc,esc));
 f((geo,cor,px=0,py=0,pz=0,rx=0,ry=0,rz=0,sx=1,sy=1,sz=1)=>{const M=new THREE.Matrix4().compose(new V3(px,py,pz),new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz)),new V3(sx,sy,sz));junta(geo,cor,base2.clone().multiply(M))})};
const O={
pinheiro:p=>{p(G.cil(.06,.08,.3),'#6b4527',0,.15);p(G.cone(.42,.6,7),'#2f7d56',0,.52);p(G.cone(.33,.55,7),'#3b9163',0,.86,0,0,.4);p(G.cone(.22,.5,7),'#53ab73',0,1.2,0,0,.8)},
montanha:p=>{p(G.cone(.85,1.5,6),'#5a4ab0',0,.7);p(G.cone(.345,.61,6),'#f3edff',0,1.16);p(G.cone(.5,.8,5),'#6b5ac2',.6,.35,.2)},
observatorio:p=>{p(G.cil(.4,.45,.5,10),'#efe6ff',0,.25);p(G.meia(.42),'#8f7ce0',0,.5);p(G.cil(.06,.08,.7),'#fff6e2',.2,.85,.1,0,0,-.7)},
acacia:p=>{p(G.cil(.05,.08,.8),'#5e3a1e',0,.4);p(G.cil(.6,.42,.16,8),'#9aa040',0,.88);p(G.cil(.38,.3,.13,8),'#b7b650',.25,1.06)},
cupim:p=>{p(G.cone(.32,1,6),'#c26a35',0,.45);p(G.cone(.2,.6,5),'#d98a4a',.24,.26)},
palmeira:p=>{for(let k=0;k<5;k++)p(G.cil(.05,.06,.26),'#9a6b3d',k*k*.018,.12+k*.23);for(let k=0;k<7;k++)p(G.cone(.13,.75,4),k%2?'#2f9f6f':'#4fc08d',.3+Math.cos(k*.9)*.32,1.2,Math.sin(k*.9)*.32,0,-k*.9,-1.95,1,1,.35)},
cogumelo:p=>{p(G.cil(.09,.13,.75),'#e6ffcf',0,.37);p(G.meia(.5),'#4fd39a',0,.68,0,0,0,0,1,.85,1);p(G.cil(.5,.3,.07,10),'#f2ffb0',0,.68);for(let k=0;k<5;k++)p(G.bola(.065,0),'#f2ffb0',Math.cos(k*1.26)*.33,.96,Math.sin(k*1.26)*.33)},
eolica:p=>{p(G.cil(.03,.06,1.4),'#fff0e4',0,.7);for(let k=0;k<3;k++){const a=k*2.094+.5;p(G.cx(.09,.68,.03),'#ffffff',Math.sin(a)*.34,1.4+Math.cos(a)*.34,.08,0,0,-a)}p(G.bola(.07,0),'#ffb080',0,1.4,.08)},
torre:p=>{for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,1]])p(G.cil(.02,.028,1.3,4),'#54274f',a*.1,.62,b*.1,b*-.13,0,a*.13);p(G.cx(.8,.04,.04),'#54274f',0,.95);p(G.cx(.6,.04,.04),'#54274f',0,1.15)},
predio:(p,r)=>{const h=.6+r()*1,w=.34+r()*.16;p(G.cx(w,h,w),r()<.5?'#8b6fb0':'#6d5a9a',0,h/2);p(G.cx(w+.05,.05,w+.05),'#efe0ee',0,h);for(let a=0;a<2;a++)for(let b=0;b<Math.floor(h/.2)-1;b++)for(let k=0;k<4;k++)if(r()<.62)p(G.cx(.075,.09,.02),'#ffe08e',Math.sin(k*1.571)*(w/2+.005)+Math.cos(k*1.571)*(a-.5)*.17,.2+b*.2,Math.cos(k*1.571)*(w/2+.005)-Math.sin(k*1.571)*(a-.5)*.17,0,k*1.571)},
arvore:p=>{p(G.cil(.06,.09,.5),'#5b2f16',0,.25);p(G.bola(.42,1),'#dd6a26',0,.75);p(G.bola(.3,1),'#f5a83c',-.2,.98,.12);p(G.bola(.27,1),'#c9501f',.26,.72,.12)},
estufa:p=>{p(G.cil(.62,.62,.32,12),'#c9f5df',0,.16);p(G.meia(.62),'#dffbea',0,.32);for(let k=0;k<6;k++)p(G.cx(.035,.34,.035),'#2c8a66',Math.cos(k*1.047)*.63,.16,Math.sin(k*1.047)*.63);p(G.cil(.65,.65,.05,12),'#2c8a66',0,.33);p(G.cil(.1,.1,.1,8),'#2c8a66',0,.95)},
banco:p=>{p(G.cx(1.3,.12,.8),'#e7dcc2',0,.06);p(G.cx(1,.5,.55),'#7f98a4',0,.36);for(let k=0;k<5;k++)p(G.cil(.05,.05,.5,7),'#fff6e2',-.48+k*.24,.36,.33);p(G.cx(1.25,.09,.78),'#e7dcc2',0,.65);p(G.cil(.0,.72,.3,4),'#fff6e2',0,.84,0,0,.785,0,.88,1,.55)},
moedas:p=>{[[0,5],[.32,3],[-.1,2,.32]].forEach(([x,n,z=0])=>{for(let k=0;k<n;k++)p(G.cil(.17,.17,.085,12),k%2?'#f6cf5e':'#d99a2b',x,.045+k*.09,z)})}};
const LISTA={'01':['montanha','montanha','observatorio'],'02':['pinheiro','pinheiro','pinheiro'],'03':['acacia','acacia','cupim'],'04':['palmeira'],'05':['cogumelo'],'06':['eolica','torre','eolica'],'07':['predio'],'08':['arvore'],'09':['palmeira','estufa','palmeira'],'10':['banco','moedas','moedas','pinheiro']};
/* lugares dos bichos: fileiras voltadas para o sul; o cenário fica atrás e nas pontas */
const lugares=n=>{const f=n<=3?[n]:n<=5?[Math.floor(n/2),Math.ceil(n/2)]:n<=7?[3,n-3]:n===8?[3,3,2]:[3,3,3],P=[];f.forEach((q,l)=>{for(let k=0;k<q;k++)P.push([(k-(q-1)/2)*(q>3?.18:n<4?.25:l===2?.25:.225)+(l%2?.02:0),.1-l*.265+(f.length===1?-.2:f.length===3?(l===1?.1:.13):0)])});return P};
const LUG=T.map(t=>lugares(t.jogos.length));
T.forEach((t,i)=>{const r=rnd(i+30),L=LISTA[t.n],feitos=[];let q=0;for(let k=0;k<1600&&q<(t.n==='07'?26:t.n==='10'?15:t.n==='02'?26:17);k++){const a=r()*6.283,d=Math.sqrt(r())*RAIO[i]*.95,x=Math.cos(a)*d,y=Math.sin(a)*d;if((y<.02&&(d<RAIO[i]*.72||['07','10','04'].includes(t.n)))||LUG[i].some(p=>Math.hypot((p[0]-x)*.8,p[1]-y)<(y>p[1]?.075:.13))||feitos.some(p=>Math.hypot(p[0]-x,p[1]-y)<.075))continue;const n=L[q%L.length];feitos.push([x,y]);planta(i,x,y,n==='banco'?0:(r()-.5)*.8,(.62+r()*.3)*(y<-.1?.72:1),p=>O[n](p,r));q++}});
{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(PV,3));g.setAttribute('color',new THREE.Float32BufferAttribute(PC,3));g.computeVertexNormals();mundo.add(new THREE.Mesh(g,new THREE.MeshLambertMaterial({vertexColors:true,flatShading:true,side:THREE.DoubleSide})))}
/* nuvens e estrelas */
const nuvens=new THREE.Group();mundo.add(nuvens);{const r=rnd(77),m=new THREE.MeshLambertMaterial({color:0xffffff,flatShading:true});for(let i=0;i<9;i++){const d=dir((r()<.5?1:-1)*(1.02+r()*.25)*(i%3?1:0)+(r()-.5)*.12,i*.7+r()),g=new THREE.Group();for(let k=0;k<4;k++){const b=new THREE.Mesh(G.bola(.34+r()*.22,1),m);b.position.set((k-1.5)*.42,r()*.12,r()*.2);b.scale.y=.62;g.add(b)}g.position.copy(d.multiplyScalar(R+1.9));g.quaternion.setFromUnitVectors(new V3(0,1,0),g.position.clone().normalize());g.scale.setScalar(.8);nuvens.add(g)}}
const ceu=[];{const r=rnd(5);for(let i=0;i<500;i++)ceu.push(new V3(r()-.5,r()-.5,r()-.5).normalize().multiplyScalar(80+r()*20))}
const estrelas=new THREE.Points(new THREE.BufferGeometry(),new THREE.PointsMaterial({color:0xfff4d6,size:2,sizeAttenuation:false,transparent:true,opacity:.75}));estrelas.frustumCulled=false;cena.add(estrelas);
{const c=document.createElement('canvas');c.width=c.height=256;const q=c.getContext('2d'),g=q.createRadialGradient(128,128,80,128,128,128);g.addColorStop(0,'rgba(150,225,240,.75)');g.addColorStop(.35,'rgba(110,200,230,.3)');g.addColorStop(1,'rgba(100,190,230,0)');q.fillStyle=g;q.fillRect(0,0,256,256);const s=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(c),depthWrite:false}));s.scale.setScalar(30.5);cena.add(s)}
/* câmera: lo e la giram o mundo; z vai do planeta inteiro (0) ao continente (1) */
const BI=[];let E={lo:.35,la:.1,z:0},A={...E},vel=0,pega=null,moveu=0;
const pos=()=>{const z=E.z;mundo.rotation.set(0,0,0);mundo.rotateX(E.la);mundo.rotateY(E.lo);
 const longe=cel?48:41,d=longe+((cel?(altura>130?26.4:24.5):22.2)-longe)*z;cam.position.set(0,z*(cel?10.5:9.6),d);cam.lookAt(0,z*(cel?5.2:6.1),z*7);
 cam.setViewOffset(W,H,cel?0:-(W*.15),cel?z*(H*.03+(altura-60)*.5-14)-(1-z)*26:H*.035,W,H)};
const mira=ja=>{if(foco>=0){const c=C[foco];let d=(-Math.atan2(c.x,c.z)-A.lo)%6.28319;if(d>Math.PI)d-=6.28319;if(d<-Math.PI)d+=6.28319;A.lo+=d;A.la=Math.asin(c.y)-(cel?.62:.72);A.z=1}else{A.z=0;A.la=.1}vel=0;if(ja||calmo)E={...A}};
const ray=new THREE.Raycaster(),aponta=e=>{const r=tela3d.getBoundingClientRect();ray.setFromCamera(new THREE.Vector2((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2),cam)};
const bichoEm=e=>{aponta(e);const h=ray.intersectObjects(BI.map(o=>o.m)).filter(h=>{const o=h.object.o;return o.vis&&h.uv&&o.alfa(h.uv)});return h[0]&&h[0].object.o};
tela3d.addEventListener('pointerdown',e=>{pega={x:e.clientX,y:e.clientY,lo:A.lo,la:A.la,mouse:e.pointerType==='mouse'};moveu=0;vel=0});
addEventListener('pointermove',e=>{if(!pega){if(e.pointerType==='mouse'&&vivo){const o=e.target===tela3d?bichoEm(e):null;BI.forEach(b=>b.sob=b===o);tela3d.style.cursor=o?'pointer':''}return}
 const dx=e.clientX-pega.x,dy=e.clientY-pega.y;moveu=Math.max(moveu,Math.abs(dx)+Math.abs(dy)*(pega.mouse?1:.3));const k=foco>=0?.0028:.0062,n=pega.lo+dx*k;vel=(n-A.lo)*.5;A.lo=n;if(pega.mouse)A.la=Math.max(-1,Math.min(1,pega.la+dy*k))});
addEventListener('pointerup',e=>{if(!pega)return;pega=null;if(moveu>7||e.target!==tela3d)return;const o=bichoEm(e);if(o)return foco===o.i?o.j.a.click():vai(o.i);
 aponta(e);const h=ray.intersectObject(mundo.children[0])[0];if(h){const[m,k]=terra(mundo.worldToLocal(h.point.clone()).normalize());if(m>-.05&&k!==foco)vai(k)}});
addEventListener('pointercancel',()=>pega=null);
const pv=new V3(),vc=new V3(),v=new V3(),n=new V3(),eixo=new V3(0,0,1),q=new THREE.Quaternion(),inv=new THREE.Quaternion();
const tela=w=>{v.copy(w).project(cam);return[(v.x+1)*W/2,(1-v.y)*H/2]};
/* aparelho lento: baixa a nitidez antes de deixar travar */
let ant=0,soma=0,qt=0,nit=ren.getPixelRatio(),t=0,rodando=0,perto=false,lado=8,texto=[cel?W:W*.42,cel?170:350];
const ritmo=ms=>{const d=ms-ant;ant=ms;if(d<=0||d>400)return 0;soma+=d;if(++qt===45){if(soma/qt>34&&nit>1){nit=Math.max(1,nit-.4);ren.setPixelRatio(nit);mede()}soma=qt=0}return d};
const quadro=ms=>{rodando=0;if(!vivo||!perto)return;const dt=ritmo(ms);if(!parado)t+=dt/1000;
 if(!pega){A.lo+=vel;vel=calmo||Math.abs(vel)<1e-5?0:vel*.94;if(foco<0&&!parado&&Math.abs(vel)<.001)A.lo+=.0012}const k=calmo?1:.07;for(const x of['lo','la','z'])E[x]+=(A[x]-E[x])*k;pos();nuvens.rotation.y=t*.012;mundo.updateMatrixWorld();cam.updateMatrixWorld();inv.copy(mundo.quaternion).invert();
 for(const o of BI){n.copy(o.d).applyQuaternion(mundo.quaternion);pv.copy(n).multiplyScalar(R);const hz=vc.copy(cam.position).sub(pv).normalize().dot(n),alto=o.alto||o.sob;o.op+=((o.i===foco?1:1-E.z)-o.op)*(calmo?1:.12);o.m.material.opacity=o.op;o.vis=hz>.02&&o.op>.4;o.m.visible=hz>-.22;o.m.material.depthTest=hz<.02;o.m.renderOrder=2-hz;const ang=Math.atan2(-n.x*.8,Math.max(n.y,0)*.6+.75);
  const pulo=parado?0:Math.abs(Math.sin(t*2+o.k*1.3))*.06+(alto?Math.abs(Math.sin(t*6))*.35:0);o.m.position.copy(o.d).multiplyScalar(R+o.h+pulo);q.setFromAxisAngle(eixo,ang*.9);o.m.quaternion.copy(inv).multiply(cam.quaternion).multiply(q);o.e+=((alto?1.22:1)-o.e)*.15;const enc=o.e*(.82+.18*E.z);o.m.scale.set(o.w*enc,o.a2*enc,1);
  const mostra=E.z>.75&&o.i===foco||E.z<.3&&o.sob&&o.vis;o.el.classList.toggle('some',!mostra);if(mostra){const[x,y]=tela(n.multiplyScalar(R+o.h).setZ(n.z+.1));o.el.style.transform=`translate(${x}px,${y+1}px) translateX(-50%)`}}
 rotulos.forEach((b,i)=>{n.copy(alvos[i]).applyQuaternion(mundo.quaternion);const mo=n.z>.33&&E.z<.35;b.classList.toggle('some',!mo);if(!mo)return;let[x,y]=tela(n.multiplyScalar(R+2.1));const meio=(b.meio=b.meio||b.offsetWidth/2)+lado;x=Math.max(meio,Math.min(W-meio,x));if(!cel&&y<92&&x>W-meio-250)y=92;b.style.transform=`translate(${x}px,${y}px) translate(-50%,-50%)`});
 ren.render(cena,cam);liga()};
const alvos=T.map((t,i)=>ponto(i,0,RAIO[i]+.03));
const liga=()=>{if(!rodando&&vivo&&perto)rodando=requestAnimationFrame(quadro)};
const mede=()=>{if(!vivo)return;W=palco.clientWidth;H=palco.clientHeight;cel=W<700;ren.setSize(W,H,false);cam.aspect=W/H;cam.fov=cel?Math.min(60,34*Math.max(1,.86/(W/H)*.95)):34;cam.updateProjectionMatrix();
 /* estrela atrás do texto de abertura parece acento ou sujeira: fica de fora */
 const z=E.z,c=capa.getBoundingClientRect(),p=palco.getBoundingClientRect();if(c.height)texto=[c.right-p.left+14,c.bottom-p.top+10];lado=cel?8:parseFloat(getComputedStyle(painel).left);E.z=0;pos();cam.updateMatrixWorld();const v=[];for(const e of ceu){const[x,y]=tela(e);if(x>texto[0]||y>texto[1])v.push(e.x,e.y,e.z)}E.z=z;estrelas.geometry.setAttribute('position',new THREE.Float32BufferAttribute(v,3))};
let largura=W;new ResizeObserver(()=>{mede();if(vivo&&palco.clientWidth!==largura){largura=palco.clientWidth;pinta();mira(true)}}).observe(palco);
new IntersectionObserver(es=>{perto=es[es.length-1].isIntersecting;liga()}).observe(palco);
tela3d.addEventListener('webglcontextlost',()=>{modo(false);troca.hidden=true});
/* recorte de papel: silhueta engrossada em cor de papel atrás da figura */
const recorte=(img,lado,b)=>{const k=lado/Math.max(img.naturalWidth||1,img.naturalHeight||1),w=Math.round(img.naturalWidth*k),h=Math.round(img.naturalHeight*k),c=document.createElement('canvas'),s=document.createElement('canvas');c.width=w+b*2;c.height=h+b*2;s.width=w;s.height=h;let g=s.getContext('2d');g.drawImage(img,0,0,w,h);g.globalCompositeOperation='source-in';g.fillStyle='#fffaf0';g.fillRect(0,0,w,h);g=c.getContext('2d');for(let i=0;i<28;i++){const a=i/28*6.283;for(const f of[1,.5])g.drawImage(s,b+Math.cos(a)*b*f,b+Math.sin(a)*b*f)}g.drawImage(img,b,b,w,h);return c};
T.forEach((t,i)=>t.jogos.forEach((j,k)=>{const img=new Image();img.onload=()=>{
 const cv=recorte(img,300,7),tx=new THREE.CanvasTexture(cv);tx.anisotropy=4;const[x,y]=LUG[i][k],d=ponto(i,x,y),geo=new THREE.PlaneGeometry(1,1);geo.translate(0,.5,0);const m=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({map:tx,transparent:true,alphaTest:.35,side:THREE.DoubleSide}));
 const tam=j.ic?1.3:t.jogos.length<4?2.7:t.jogos.length>7?2:2.3,kk=tam/Math.max(cv.width,cv.height*1.1),px=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data,el=cria('span','pl-nome some');el.textContent=j.nome;camada.append(el);
 const o={j,i,k,d,m,el,op:1,e:calmo?1:.2,h:alturaT(terra(d)[0])+.02,w:cv.width*kk,a2:cv.height*kk,alfa:u=>px[(Math.floor((1-u.y)*(cv.height-1))*cv.width+Math.floor(u.x*(cv.width-1)))*4+3]>40};m.o=o;mundo.add(m);BI.push(o);
 for(const[ev,s]of[['mouseenter',1],['focus',1],['mouseleave',0],['blur',0]])j.a.addEventListener(ev,()=>o.alto=s)};img.src=j.src}));
mede();mira(true);cena3d={mira,liga};palco.classList.add('pronto');liga()}

/* ---------- chegada ---------- */
let pedido=false;const chega=()=>{if(pedido)return;pedido=true;const s=document.createElement('script');s.src='js/vendor/three.min.js';const falha=()=>{modo(false);troca.hidden=true};s.onerror=falha;s.onload=()=>{try{monta()}catch(e){falha()}};document.head.append(s)};
modo(!(navigator.connection&&navigator.connection.saveData));
if('IntersectionObserver'in window)new IntersectionObserver((es,o)=>{if(vivo&&es.some(e=>e.isIntersecting)){o.disconnect();chega()}},{rootMargin:'900px'}).observe(palco);else chega();
doEndereco();
/* figuras e letras que chegam depois mudam a altura da página: confere o lugar uma última vez */
addEventListener('load',()=>setTimeout(()=>{doEndereco();chegando=false},60));
})();
