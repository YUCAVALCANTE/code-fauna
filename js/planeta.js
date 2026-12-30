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
const borda=cor=>{const c=cria('canvas','pl-borda'),g=c.getContext('2d'),r=rnd(12);c.setAttribute('aria-hidden','true');c.width=480;c.height=8;g.fillStyle=cor||getComputedStyle(palco.parentElement).backgroundColor;for(let y=0;y<8;y++)for(let x=0;x<480;x++)if(r()>(y+.6)/8)g.fillRect(x,y,1,1);return c};
const emcima=borda(),embaixo=borda('#0b1b2e');embaixo.classList.add('fim');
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
/* no celular o continente não abre por cima do globo: a página desce até a ilha dele, com os jogos (js/ilhas.js) */
const naIlha=()=>innerWidth<=700;
const vai=(i,ja)=>{if(i>=0&&vivo&&naIlha()){const h=document.getElementById('ti-'+T[i].n);h.focus({preventScroll:true});h.closest('.ilha').scrollIntoView({behavior:calmo||ja?'instant':'smooth'});return}
 const mudou=i!==foco;foco=i;pinta();if(cena3d)cena3d.mira(ja);if(mudou&&vivo)aviso.textContent=i<0?capa.querySelector('h2').textContent:T[i].h3.textContent+'. '+T[i].li.querySelector('.tr-n').textContent};
volta.addEventListener('click',()=>{const i=foco;vai(-1);abas[i].focus({preventScroll:true})});
pausa.addEventListener('click',()=>{parado=!parado;pausa.classList.toggle('parada',parado);rotula(pausa,parado?'Animar':'Pausar',parado?'Play':'Pause')});
troca.addEventListener('click',()=>{modo(!vivo);if(vivo)chega();palco.scrollIntoView({block:'start'})});
palco.addEventListener('keydown',e=>{if(e.key==='Escape'&&vivo&&foco>=0){const t=T[foco];if(t.mais.open){t.mais.open=false;t.mais.firstElementChild.focus()}else volta.click()}});
T.forEach(t=>t.mais.addEventListener('toggle',()=>{const a=t.mais.open;t.li.classList.toggle('lendo',a);if(vivo&&t===T[foco])altura=a?Math.min(185,t.mais.lastElementChild.offsetHeight):t.ul.offsetHeight}));
/* #trilha-04 no endereço ou num atalho da página pousa no continente */
let chegando=true;
const doEndereco=()=>{const m=/^#trilha-(\d\d)$/.exec(location.hash),i=m?T.findIndex(t=>t.n===m[1]):-1;if(i<0||!vivo)return;vai(i,chegando);if(!naIlha())palco.scrollIntoView({block:'start',behavior:chegando?'instant':'auto'})};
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
/* cenário em gravura, de frente para quem olha, como os bichos (ferramentas/gerar_cenario.py): altura, quantos desenhos e largura em relação à altura */
const GRAVURA={pinheiro:[1.75,2,.6],acacia:[1.35,2,1.4],selva:[1.85,2,.8],outono:[1.7,2,.75],palmeira:[1.75,2,.76],estufa:[1.25,1,1.5],montanha:[1.9,2,1.2],observatorio:[1.4,1,.8],cupim:[1.15,2,.95],predio:[1.95,3,.45],torre:[1.95,1,.58],turbina:[2,2,.6],banco:[1.35,1,1.4],moedas:[.75,2,1.1]},MATO=[];
const LISTA={'01':['montanha','montanha','observatorio'],'02':['pinheiro'],'03':['acacia','acacia','cupim'],'04':['palmeira'],'05':['selva'],'06':['turbina','torre'],'07':['predio'],'08':['outono'],'09':['palmeira','estufa','palmeira'],'10':['banco','moedas','pinheiro','moedas']};
/* lugares dos bichos: fileiras voltadas para o sul; o cenário fica atrás e nas pontas */
const lugares=n=>{const f=n<=3?[n]:n<=5?[Math.floor(n/2),Math.ceil(n/2)]:n<=7?[3,n-3]:n===8?[3,3,2]:n===9?[3,3,3]:n===10?[3,4,3]:n===11?[4,4,3]:[4,4,4],P=[];f.forEach((q,l)=>{for(let k=0;k<q;k++)P.push([(k-(q-1)/2)*(q>3?.195:n<4?.27:q===2?.29:l===2?.25:.225)+(l%2?.02:0),.1-l*.265+(f.length===1?-.2:f.length===3?(n>9?[.05,.055,.12][l]:l===1?.1:.13):l?-.03:.02)])});return P};
const LUG=T.map(t=>lugares(t.jogos.length));
/* bicho sempre na frente do cenário e das nuvens (renderOrder); cada peça ainda procura um lugar em terra firme, longe das outras, sem cobrir bicho nem nome e sem virar chapéu de ninguém */
T.forEach((t,i)=>{const r=rnd(i+30),L=LISTA[t.n],feitos=[],conta={},teto=LUG[i].length<4?.32:.21;for(let k=0,q=0;k<1600&&q<15;k++){const a=r()*6.283,d=Math.sqrt(r())*RAIO[i]*.95,x=Math.cos(a)*d,y=Math.sin(a)*d,tipo=L[q%L.length],[al,nd,lg]=GRAVURA[tipo],alt=al*(.82+r()*.32)*(y<-.1?.72:1),ponta=y+alt*.115,meia=alt*lg*.05;
 if(terra(ponto(i,x,y))[0]<.03||LUG[i].some(p=>Math.abs(p[0]-x)<(y<p[1]+.05?.105+meia:.075+meia*.8)&&(y<p[1]?ponta>p[1]-.085:y-p[1]<teto))||feitos.some(p=>Math.hypot(p[0]-x,(p[1]-y)*.9)<.115))continue;
 feitos.push([x,y]);MATO.push({i,d:ponto(i,x,y),src:tipo+'-'+(1+(conta[tipo]=(conta[tipo]||0)+1)%nd),alt});q++}});
/* nuvens: moram no mar aberto entre os continentes, de frente para quem olha, e vão e voltam devagar com a sombra */
const NUVENS=[],giroN=new THREE.Quaternion();{const r=rnd(77);[[1,.8],[3,.74],[5,.82],[7,.76],[9,.8],[0,-.25],[4,-.25],[7,.02]].forEach(([k,la],i)=>NUVENS.push({d:dir(la,k*Math.PI/5+(r()-.5)*.1),src:'nuvem-'+(1+i%4),larg:(la<0?1.7:2.2)+r()*.8,op:1,k:i}))}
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
const pv=new V3(),vc=new V3(),v=new V3(),n=new V3(),eixo=new V3(0,0,1),norte=new V3(0,1,0),q=new THREE.Quaternion(),inv=new THREE.Quaternion();
const tela=w=>{v.copy(w).project(cam);return[(v.x+1)*W/2,(1-v.y)*H/2]};
/* aparelho lento: baixa a nitidez antes de deixar travar */
let ant=0,soma=0,qt=0,nit=ren.getPixelRatio(),t=0,rodando=0,perto=false,lado=8,texto=[cel?W:W*.42,cel?170:350];
const ritmo=ms=>{const d=ms-ant;ant=ms;if(d<=0||d>400)return 0;soma+=d;if(++qt===45){if(soma/qt>34&&nit>1){nit=Math.max(1,nit-.4);ren.setPixelRatio(nit);mede()}soma=qt=0}return d};
const quadro=ms=>{rodando=0;if(!vivo||!perto)return;const dt=ritmo(ms);if(!parado)t+=dt/1000;
 if(!pega){A.lo+=vel;vel=calmo||Math.abs(vel)<1e-5?0:vel*.94;if(foco<0&&!parado&&Math.abs(vel)<.001)A.lo+=.0012}const k=calmo?1:.07;for(const x of['lo','la','z'])E[x]+=(A[x]-E[x])*k;pos();mundo.updateMatrixWorld();cam.updateMatrixWorld();inv.copy(mundo.quaternion).invert();
 for(const o of BI){n.copy(o.d).applyQuaternion(mundo.quaternion);pv.copy(n).multiplyScalar(R);const hz=vc.copy(cam.position).sub(pv).normalize().dot(n),alto=o.alto||o.sob;o.op+=((o.i===foco?1:1-E.z)-o.op)*(calmo?1:.12);o.m.material.opacity=o.op;o.vis=hz>.02&&o.op>.4;o.m.visible=hz>-.22;o.m.material.depthTest=hz<.02;o.m.renderOrder=8-n.y;const ang=Math.atan2(-n.x*.8,Math.max(n.y,0)*.6+.75);
  const pulo=parado?0:Math.abs(Math.sin(t*2+o.k*1.3))*.06+(alto?Math.abs(Math.sin(t*6))*.35:0);o.m.position.copy(o.d).multiplyScalar(R+o.h+pulo);q.setFromAxisAngle(eixo,ang*.9);o.m.quaternion.copy(inv).multiply(cam.quaternion).multiply(q);o.e+=((alto?1.22:1)-o.e)*.15;const enc=o.e*(.82+.18*E.z);o.m.scale.set(o.w*enc,o.a2*enc,1);
  const mostra=E.z>.75&&o.i===foco||E.z<.3&&o.sob&&o.vis;o.el.classList.toggle('some',!mostra);if(mostra){const[x,y]=tela(n.multiplyScalar(R+o.h).setZ(n.z+.1));o.el.style.transform=`translate(${x}px,${y+1}px) translateX(-50%)`}}
 for(const o of MATO)if(o.m){n.copy(o.d).applyQuaternion(mundo.quaternion);pv.copy(n).multiplyScalar(R);const hz=vc.copy(cam.position).sub(pv).normalize().dot(n);o.m.visible=hz>-.22;o.m.material.depthTest=hz<.02;o.m.renderOrder=3-n.y;q.setFromAxisAngle(eixo,Math.atan2(-n.x*.8,Math.max(n.y,0)*.6+.75)*.9);o.m.quaternion.copy(inv).multiply(cam.quaternion).multiply(q)}
 for(const o of NUVENS)if(o.m){pv.copy(o.d).applyQuaternion(giroN.setFromAxisAngle(norte,Math.sin(t*.07+o.k*1.7)*.1));n.copy(pv).applyQuaternion(mundo.quaternion);const sobre=foco>=0&&pv.dot(C[foco])>.74;o.op+=((sobre?0:1)-o.op)*(calmo?1:.06);o.m.material.opacity=o.op;o.s.material.opacity=o.op*.24*Math.max(0,Math.min(1,(n.z-.35)*3));o.m.visible=o.s.visible=o.op>.02;o.m.position.copy(pv).multiplyScalar(R+1.7);q.setFromAxisAngle(eixo,-n.x*.35);o.m.quaternion.copy(inv).multiply(cam.quaternion).multiply(q);o.s.position.copy(pv).multiplyScalar(R+.5);o.s.quaternion.setFromUnitVectors(eixo,pv)}
 rotulos.forEach((b,i)=>{n.copy(alvos[i]).applyQuaternion(mundo.quaternion);const mo=n.z>.33&&E.z<.35;b.classList.toggle('some',!mo);if(!mo)return;let[x,y]=tela(n.multiplyScalar(R+2.1));const meio=(b.meio=b.meio||b.offsetWidth/2)+lado;x=Math.max(meio,Math.min(W-meio,x));if(!cel&&y<92)x=Math.min(x,W-meio-212);b.style.transform=`translate(${x}px,${y}px) translate(-50%,-50%)`});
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
 const tam=j.ic?1.3:t.jogos.length<4?2.7:t.jogos.length>6?2:2.3,kk=tam/Math.max(cv.width,cv.height*1.1),px=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data,el=cria('span','pl-nome some');el.textContent=j.nome;camada.append(el);
 const o={j,i,k,d,m,el,op:1,e:calmo?1:.2,h:alturaT(terra(d)[0])+.02,w:cv.width*kk,a2:cv.height*kk,alfa:u=>px[(Math.floor((1-u.y)*(cv.height-1))*cv.width+Math.floor(u.x*(cv.width-1)))*4+3]>40};m.o=o;mundo.add(m);BI.push(o);
 for(const[ev,s]of[['mouseenter',1],['focus',1],['mouseleave',0],['blur',0]])j.a.addEventListener(ev,()=>o.alto=s)};img.src=j.src}));
/* figuras do cenário: cada desenho é baixado uma vez */
const tl=new THREE.TextureLoader(),desenhos={},poe=(o,feito)=>{const u='img/planeta/cenario/'+o.src+'.webp';(desenhos[u]=desenhos[u]||new Promise(ok=>tl.load(u,x=>{x.anisotropy=4;ok(x)}))).then(feito)};
const placa=(tx,mais)=>new THREE.MeshBasicMaterial(Object.assign({map:tx,transparent:true,side:THREE.DoubleSide,depthWrite:false},mais));
MATO.forEach(o=>poe(o,tx=>{const g=new THREE.PlaneGeometry(o.alt*tx.image.width/tx.image.height,o.alt);g.translate(0,o.alt/2,0);o.m=new THREE.Mesh(g,placa(tx));o.m.position.copy(o.d).multiplyScalar(R+alturaT(terra(o.d)[0])-.02);mundo.add(o.m)}));
NUVENS.forEach(o=>poe(o,tx=>{const a=o.larg*tx.image.height/tx.image.width;o.m=new THREE.Mesh(new THREE.PlaneGeometry(o.larg,a),placa(tx));o.m.renderOrder=5;o.s=new THREE.Mesh(new THREE.PlaneGeometry(o.larg*.9,a*.8),placa(tx,{color:0x04182a}));o.s.renderOrder=1;mundo.add(o.m,o.s)}));
mede();mira(true);cena3d={mira,liga};palco.classList.add('pronto');liga()}

/* ---------- chegada ---------- */
let pedido=false;const chega=()=>{if(pedido)return;pedido=true;const s=document.createElement('script');s.src='js/vendor/three.min.js';const falha=()=>{modo(false);troca.hidden=true};s.onerror=falha;s.onload=()=>{try{monta()}catch(e){falha()}};document.head.append(s)};
modo(!(navigator.connection&&navigator.connection.saveData));
if('IntersectionObserver'in window)new IntersectionObserver((es,o)=>{if(vivo&&es.some(e=>e.isIntersecting)){o.disconnect();chega()}},{rootMargin:'900px'}).observe(palco);else chega();
doEndereco();
/* figuras e letras que chegam depois mudam a altura da página: confere o lugar uma última vez */
addEventListener('load',()=>setTimeout(()=>{doEndereco();chegando=false},60));
})();
