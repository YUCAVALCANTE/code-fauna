/* Code Fauna · cenário em pixel art desenhado por código: capa animada, bordas que se desfazem,
   faixa de floresta, grama do rodapé, cartões de evento, entrada em cascata e a escolha do cenário
   (floresta ou oceano e as quatro estações). O dia, a noite, a estação inicial e o tempo (nuvens,
   chuva, tempestade) seguem São Paulo. Os mascotes vêm de js/bichos-pixel.js.
   Nas festas do ano (Natal, Ano-Novo, Carnaval, junina, 19/08 e 12/12) a cena ganha enfeites.
   Para testar: ?data=2027-02-08&hora=18:40&tempo=limpo|nublado|garoa|chuva|tempestade
   Respeita "reduzir movimento": desenha uma vez e não anima. */
(()=>{
const reduz=matchMedia('(prefers-reduced-motion: reduce)').matches;
const guardado=(()=>{try{return JSON.parse(localStorage.getItem('code-fauna-cenario'))||{};}catch(e){return {};}})();
const uma=(v,op,padrao)=>op.includes(v)?v:padrao;
const naSessao=(k,v)=>{try{if(v===undefined)return sessionStorage.getItem(k);sessionStorage.setItem(k,v);}catch(e){}return null;};
/* ---------- São Paulo: hora, sol, estação e tempo ---------- */
const TESTE=new URLSearchParams(location.search);
const TEMPOS=['limpo','nublado','garoa','chuva','tempestade'];
/* relógio de São Paulo (UTC-3 o ano todo): use os métodos getUTC* */
function agoraSP(){const d=new Date(Date.now()-108e5),h=/^(\d{1,2}):(\d{2})$/.exec(TESTE.get('hora')||'');if(h)d.setUTCHours(+h[1],+h[2],0);const q=/^(\d{4})-(\d{2})-(\d{2})$/.exec(TESTE.get('data')||'');if(q)d.setUTCFullYear(+q[1],+q[2]-1,+q[3]);return d;}
/* nascer e pôr do sol na cidade, em minutos do dia (fórmula da NOAA) */
function solSP(d){const lat=-23.55*Math.PI/180,lon=-46.63,dia=(Date.UTC(d.getUTCFullYear(),d.getUTCMonth(),d.getUTCDate())-Date.UTC(d.getUTCFullYear(),0,1))/864e5,g=2*Math.PI/365*dia;
  const eq=229.18*(.000075+.001868*Math.cos(g)-.032077*Math.sin(g)-.014615*Math.cos(2*g)-.040849*Math.sin(2*g));
  const dec=.006918-.399912*Math.cos(g)+.070257*Math.sin(g)-.006758*Math.cos(2*g)+.000907*Math.sin(2*g)-.002697*Math.cos(3*g)+.00148*Math.sin(3*g);
  const ha=Math.acos(Math.cos(90.833*Math.PI/180)/(Math.cos(lat)*Math.cos(dec))-Math.tan(lat)*Math.tan(dec))*180/Math.PI,meio=720-4*lon-eq-180;
  return {nasce:meio-4*ha,poe:meio+4*ha};}
/* aurora e poente duram um pouco antes e depois do horário exato */
function faseSP(){const d=agoraSP(),m=d.getUTCHours()*60+d.getUTCMinutes(),{nasce,poe}=solSP(d);return m<nasce-20||m>=poe+20?'noite':m<nasce+35?'aurora':m>=poe-35?'poente':'dia';}
function estacaoSP(){const d=agoraSP(),n=(d.getUTCMonth()+1)*100+d.getUTCDate();return n>=1221||n<320?'verao':n<621?'outono':n<922?'inverno':'primavera';}
/* domingo de Páscoa (algoritmo gregoriano anônimo), em UTC */
function pascoa(a){const b=a%19,c=Math.floor(a/100),d=a%100,e=Math.floor(c/4),f=c%4,g=Math.floor((8*c+13)/25),h=(19*b+c-e-g+15)%30,i=Math.floor(d/4),k=d%4,l=(32+2*f+2*i-h-k)%7,m=Math.floor((b+11*h+22*l)/451),n=h+l-7*m+114;return Date.UTC(a,Math.floor(n/31)-1,n%31+1);}
/* Carnaval: da sexta à Quarta-feira de Cinzas (46 dias antes da Páscoa) */
/* a Code Fauna começou em 12/12/2026 (decisão 0001); no dia, a festa dela vence o Natal */
const NASCEU=2026;
function anosFauna(){return agoraSP().getUTCFullYear()-NASCEU;}
function festaSP(){const d=agoraSP(),a=d.getUTCFullYear(),n=(d.getUTCMonth()+1)*100+d.getUTCDate(),falta=(pascoa(a)-Date.UTC(a,d.getUTCMonth(),d.getUTCDate()))/864e5;
  return n===1212&&a>NASCEU?'fauna':n>=1201&&n<=1228?'natal':n>=1229||n<=102?'anonovo':falta>=46&&falta<=51?'carnaval':n>=601&&n<=630?'junina':n===819?'aniversario':'';}
let FESTA=festaSP();
const CORES=['#e5484d','#f5b83d','#3fae6a','#3f8ef0','#e86bb0','#f6f1e4'];
/* chapéus dos bichos: última linha encosta na cabeça */
const CHAPEUS={natal:['...RR.','..RRRG','.RRRR.','GGGGGG'],junina:['..YYY..','..OOO..','YYYYYYY'],aniversario:['..A..','..P..','.PAP.','.APA.','PAPAP']};
CHAPEUS.fauna=CHAPEUS.aniversario;
const CORCHAPEU={R:'#d8322b',G:'#ffffff',Y:'#e8c46a',O:'#b8562a',P:'#e86bb0',A:'#5fc4f0'};
function comChapeu(r){const h=CHAPEUS[FESTA];if(!h)return r;const w=Math.max(...r.map(l=>l.length)),meio=Math.floor(w*.5);
  let y=0;while(y<r.length&&![...(r[y].slice(meio))].some(q=>q!=='.'))y++;if(y>=r.length)return r;
  const xs=[...r[y]].map((q,i)=>q!=='.'&&i>=meio?i:-1).filter(i=>i>=0),cx=Math.round((Math.min(...xs)+Math.max(...xs))/2),lw=Math.max(...h.map(l=>l.length)),x0=cx-Math.floor(lw/2);
  const falta=Math.max(0,h.length-1-y),tw=Math.max(w,x0+lw),o=[...Array(falta).fill(''),...r].map(l=>l.padEnd(tw,'.').split(''));const base=y+falta;
  h.forEach((l,j)=>[...l].forEach((q,i)=>{const yy=base-(h.length-1)+j,xx=x0+i;if(q!=='.'&&o[yy]&&xx>=0)o[yy][xx]=q;}));return o.map(l=>l.join(''));}
let FASE=faseSP();
let MODO=FASE==='noite'?'noite':'dia';
let LUGAR=uma(guardado.lugar,['floresta','oceano'],'floresta');
let ESTACAO=uma(naSessao('code-fauna-estacao'),['primavera','verao','outono','inverno'],estacaoSP());
let TEMPO=uma(TESTE.get('tempo'),TEMPOS,'limpo');
const coberto=()=>TEMPO!=='limpo';
const molhado=()=>TEMPO==='garoa'||TEMPO==='chuva'||TEMPO==='tempestade';
/* ---------- ruído e utilidades ---------- */
const fr=v=>v-Math.floor(v);
const hash=(x,y)=>fr(Math.sin(x*127.1+y*311.7)*43758.5453);
const sm=t=>t*t*(3-2*t);
function vn(x,y){const xi=Math.floor(x),yi=Math.floor(y),xf=sm(x-xi),yf=sm(y-yi);
  const a=hash(xi,yi),b=hash(xi+1,yi),c=hash(xi,yi+1),d=hash(xi+1,yi+1);
  return a+(b-a)*xf+(c-a)*yf+(a-b-c+d)*xf*yf;}
const BAYER=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5].map(v=>v/16-.5);
const bay=(x,y)=>BAYER[(y&3)*4+(x&3)];
const cl=(v,a,b)=>v<a?a:v>b?b:v;
function off(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c;}

const PAL={
 dia:{sky:['#2b7fd6','#3a92e0','#53a7ea','#70bdf1','#93d1f6'],cloud:['#ffffff','#e6f4fd','#c4e3f7','#a3cfee'],far:['#7eb8b0','#6aa79c'],
  line:['#2a6236','#357740','#46904a'],grass:['#2a6623','#3c852c','#52a036','#69b842','#84cb55'],path:['#cfb383','#b39867','#967c53'],
  trunk:['#3b2817','#563a22','#724e2d','#8f673b'],leaf:['#174322','#215b2a','#2f7634','#47943c','#6db84c'],clover:['#1c5520','#2a752b','#40933a'],star:null,flower:['#f2d64b','#e9a23b']},
 noite:{sky:['#08100b','#0c1710','#112016','#18291d','#203424'],cloud:['#2c3d33','#24342b','#1d2b23','#17231c'],far:['#182b20','#14251b'],
  line:['#0c1910','#112115','#172b1a'],grass:['#0a160d','#0f1f12','#152a18','#1c3620','#254526'],path:['#363629','#2d2c22','#24241b'],
  trunk:['#160f09','#20160d','#2b1e13','#372819'],leaf:['#08140b','#0d1c10','#132716','#1a331d','#264425'],clover:['#09160b','#0f2112','#162d19'],star:'#efe8d8',flower:['#e3c27a','#b8923a']}
};

/* o que cada estação muda na floresta (o verão é a paleta base) */
const EST={
 primavera:{
  dia:{leaf:['#8a3a5e','#b85583','#dd7fa6','#f3a9c4','#fcd3e1'],grass:['#2f7527','#44932f','#5cb03c','#79c74a','#98da66'],flores:['#ffffff','#f7a8c8','#f2d64b','#b79af0'],cai:['#f9c3d6','#f3a9c4','#ffffff']},
  noite:{leaf:['#2a1422','#42203a','#5e3050','#7d4569','#a3688b'],grass:['#0b1a0f','#112415','#18301d','#203e25','#2a4e2e'],flores:['#a9a5a0','#8f5f78','#9a8638','#6f5f98'],cai:['#8f6079','#b48ba0']}},
 verao:{dia:{},noite:{}},
 outono:{
  dia:{sky:['#4a86c0','#6a9cc8','#93b4cb','#c3cbc2','#ecd9b2'],far:['#9c9a78','#8a8766'],line:['#7a3f1e','#a05a26','#bf7a30'],leaf:['#6e2414','#9c3a18','#c8591e','#e58a2b','#f5b945'],grass:['#5a5a1e','#77712a','#968638','#b39c48','#cdb45e'],clover:['#8a4a1a','#b0641f','#d28a2c'],flores:['#c8591e','#e58a2b','#9c3a18'],cai:['#c8591e','#e58a2b','#f5b945']},
  noite:{line:['#17100a','#1f150c','#2a1c10'],leaf:['#1f0d06','#35170a','#4f2510','#6d3816','#93531f'],grass:['#11100a','#191710','#232013','#2e2918','#3b341f'],clover:['#24140a','#33200f','#452c14'],flores:['#5a2c12','#7a451a'],cai:['#6d3816','#93531f','#a8742c']}},
 inverno:{
  dia:{sky:['#3f78ad','#5a90bf','#7ca9cd','#a2c3db','#c9dde9'],far:['#c3d5e2','#a9c0d2'],line:['#3f5f62','#5d7f80','#d5e4ec'],leaf:['#2c4a45','#456660','#a9c3cf','#dfebf1','#ffffff'],grass:['#9db8cc','#b7cddc','#d0e0ea','#e6f0f5','#fbfeff'],path:['#c9c4b8','#aeb0ae','#93989c'],clover:['#c4d6e2','#dbe8f0','#ffffff'],flores:null,cai:['#ffffff','#eef6fb']},
  noite:{sky:['#070c16','#0b1220','#111a2b','#182438','#213148'],cloud:['#33445a','#29384c','#202d3f','#192434'],far:['#1b293a','#152231'],line:['#0d1820','#14222b','#2e4356'],leaf:['#0e1a20','#16262d','#30475a','#50697e','#7d97ab'],grass:['#26364a','#30435a','#3c5169','#4b627b','#5f7890'],path:['#4a5058','#3c434d','#313842'],clover:['#2f4259','#3d536b','#516a82'],flores:null,cai:['#c9d8e4','#9fb4c6']}}
};
/* oceano: cores de dia; a noite escurece as mesmas cores */
const MAR={
 primavera:{agua:['#46c2bf','#2fa9b1','#2190a2','#18758f','#125d7a'],coral:['#f27aa8','#f7a8c8','#b79af0','#ff8f6b'],alga:['#1f7a4d','#2f9a5c','#55bd72']},
 verao:{agua:['#2fb5cf','#1f9cc0','#1783b0','#11699b','#0d5284'],coral:['#ff6f5e','#f2a03c','#e0559a','#f2d64b'],alga:['#176a4a','#238a58','#3fae6a']},
 outono:{agua:['#5aa79a','#3f8f8f','#2f7985','#256478','#1c4f66'],coral:['#c8591e','#e58a2b','#a8433a','#d9a441'],alga:['#7a4a18','#a86a22','#d2963a']},
 inverno:{agua:['#9fcfe0','#6fb0cd','#4a90b6','#33739c','#255a82'],coral:['#c9b8f0','#a9d4ea','#e6eef5','#8fb0d8'],alga:['#2f6470','#45808a','#6aa3a8']}
};
const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
const mix=(a,b,k)=>{const A=hx(a),B=hx(b);return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('');};
const CEU={aurora:['#4a5fa0','#8a74ac','#d78f9c','#f3b58a','#fbdca0'],poente:['#37427f','#745495','#c4627c','#ee8f58','#f8c878']};
const CINZA={nublado:.78,garoa:.84,chuva:.9,tempestade:.95};
function mar(){const m=MAR[ESTACAO],n=MODO==='noite',k=(CINZA[TEMPO]||0)*.5,e=(l,q)=>l.map(c=>{if(k)c=mix(c,'#3d5563',k);return n?mix(c,'#050d18',q):c;});
  return {agua:e(m.agua,.76),coral:e(m.coral,.5),alga:e(m.alga,.6),areia:e(ESTACAO==='inverno'?['#93a3ad','#b4c1c8','#d0dade','#e8eef0']:['#9a8f62','#b8a975','#d3c18c','#e9d9a6'],.72)};}
function pal(){const P={...PAL[MODO],...EST[ESTACAO][MODO]};
  if(CEU[FASE])P.sky=CEU[FASE];
  if(coberto()){const n=MODO==='noite',k=CINZA[TEMPO],f=TEMPO==='tempestade',ceu=n?(f?'#070a10':'#12181d'):(f?'#4b5661':'#8b98a3'),nv=n?(f?'#141a22':'#29313a'):(f?'#5d6872':'#b4bec6');
    P.sky=P.sky.map(c=>mix(c,ceu,k));P.cloud=P.cloud.map((c,i)=>mix(c,mix(nv,'#000000',i*.09),k));P.star=null;
    const e=n?.12:k*.3;for(const x of ['far','line','leaf','grass','clover','path'])P[x]=P[x].map(c=>mix(c,n?'#05090d':'#34434c',e));}
  if(LUGAR==='oceano'){const a=mar().alga;P.grass=[a[0],a[0],a[1],a[2],a[2]];}return P;}

/* desenha bolhas (copas e nuvens) com sombreado por luz e ruído */
function blobs(ctx,W,H,circles,cols,opt={}){
  let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  for(const c of circles){x0=Math.min(x0,c.x-c.r);y0=Math.min(y0,c.y-c.r);x1=Math.max(x1,c.x+c.r);y1=Math.max(y1,c.y+c.r);}
  x0=Math.max(0,Math.floor(x0));y0=Math.max(0,Math.floor(y0));x1=Math.min(W-1,Math.ceil(x1));y1=Math.min(H-1,Math.ceil(y1));
  const n=cols.length;
  for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){
    let best=-1,bc=null;
    for(const c of circles){const d=Math.hypot(x+.5-c.x,y+.5-c.y)/c.r;const s=1-d;if(s>best){best=s;bc=c;}}
    if(best<0)continue;
    const jag=opt.jag??.12; if(best<jag*hash(x*3,y*7))continue;
    const nx=(x-bc.x)/bc.r,ny=(y-bc.y)/bc.r;
    let v;
    if(opt.cloud){v=.9-(ny>.25?.5:0)-ny*.25+bay(x,y)*.25;if(ny>.55)v-=.25;}
    else{const l=-nx*.45-ny*.8;v=.45+l*.38+(vn(x/3.2,y/3.2)-.5)*.75+bay(x,y)*.22-(best<.12?.25:0);}
    const i=cl(Math.floor(v*n),0,n-1);
    ctx.fillStyle=cols[opt.cloud?n-1-i:i];ctx.fillRect(x,y,1,1);
  }
}

/* ---------- cenário em pixel reutilizável ---------- */
function Cena(cv,cfg){
  const ctx=cv.getContext('2d');
  const S={W:0,H:0,px:3,t:0,prog:0,mx:0};
  let bg,copaA,copaB,frente,nuvens=[],tufos=[],vagalumes=[],hs,anc={};
  function tam(){
    const r=cv.getBoundingClientRect();
    S.px=cfg.px||(r.width>900?4:3);
    S.W=Math.max(40,Math.round(r.width/S.px));S.H=Math.max(30,Math.round(r.height/S.px));
    cv.width=S.W;cv.height=S.H;monta();
  }
  function monta(){
    const {W,H}=S,P=pal(),hor=Math.round(H*(cfg.hor??.62));
    // no celular, a área do texto fica calma: sem estrelas, nuvens, vagalumes nem árvore atrás das letras
    const port=W<H*(cfg.calma?.95:1.1);S.port=port;const calma=(x,y)=>cfg.calma&&port&&x>W*.04&&x<W*.96&&y>H*.15&&y<H*.88;S.calma=calma;anc.galho=null;
    S.hor=hor;S.mar=LUGAR==='oceano';
    bg=off(W,H);const b=bg.getContext('2d');
    hs=new Float32Array(W*H);for(let y=0;y<H;y++)for(let x=0;x<W;x++)hs[y*W+x]=.55*hash(Math.floor(x/2)*1.3,Math.floor(y/2)*2.1)+.45*hash(x*1.7,y*2.3);
    if(S.mar){montaMar(b,P);montaBichos();return;}
    // céu
    for(let y=0;y<Math.min(hor+2,H);y++)for(let x=0;x<W;x++){
      const t=y/Math.max(1,hor);const i=cl(Math.floor(t*P.sky.length+bay(x,y)*.7),0,P.sky.length-1);
      b.fillStyle=P.sky[i];b.fillRect(x,y,1,1);
      if(P.star&&t<.7&&hash(x,y)>.993&&!calma(x,y)){b.fillStyle=P.star;b.fillRect(x,y,1,1);}
    }
    if(P.star&&cfg.lua!==false){const lx=Math.round(W*(port&&cfg.calma?.86:cfg.arvore==='esq'?.8:.62)),ly=Math.round(port&&cfg.calma?H*.09:hor*.25),lr=Math.max(3,Math.round(W*.018));
      for(let y=-lr;y<=lr;y++)for(let x=-lr;x<=lr;x++){if(x*x+y*y<=lr*lr){b.fillStyle=(x-lr*.3)**2+(y+lr*.2)**2<(lr*.45)**2?'#d9cfb4':'#f3ead2';b.fillRect(lx+x,ly+y,1,1);}}}
    if(MODO==='dia'&&!coberto()&&hor>4&&cfg.lua!==false){const so=ESTACAO==='verao'?1.35:ESTACAO==='inverno'?.8:1,sr=Math.max(4,Math.round(W*.02*so)),sx=Math.round(W*(port&&cfg.calma?.86:cfg.arvore==='esq'?(FASE==='dia'?.8:.865):.62)),sy=Math.round(port&&cfg.calma?H*.09:hor*(FASE==='dia'?.22:.62));
      for(let y=-sr*2;y<=sr*2;y++)for(let x=-sr*2;x<=sr*2;x++){const d=Math.hypot(x,y)/sr;if(d<=1)b.fillStyle=d<.7?'#fff6cf':'#ffe08a';else if(d<1.9&&(1.9-d)*.45>bay(sx+x,sy+y)+.5)b.fillStyle='#ffeeb0';else continue;b.fillRect(sx+x,sy+y,1,1);}}
    if(hor>4){
      // morros distantes
      for(let x=0;x<W;x++){const h=hor-Math.round(H*(.05+.09*vn(x/22,1))+H*.03*vn(x/7,5));
        for(let y=h;y<hor;y++){b.fillStyle=P.far[(y-h)<2?0:1];b.fillRect(x,y,1,1);}}
      // linha de árvores
      for(let x=0;x<W;x++){const h=hor-Math.round(H*(.012+.045*vn(x/5,3))*(.6+.8*vn(x/30,9)));
        for(let y=h;y<=hor;y++){const i=cl(Math.floor(((y-h)/Math.max(1,hor-h))*-1.5+2.2+bay(x,y)+(vn(x/2,y/2)-.5)),0,2);b.fillStyle=P.line[i];b.fillRect(x,y,1,1);}}
    }
    // chão
    for(let y=Math.max(0,hor);y<H;y++)for(let x=0;x<W;x++){
      const t=(y-hor)/Math.max(1,H-hor);const n=vn(x/7,y/3.5);
      const n2=vn(x/2.2,y/1.6);let v=.95-t*.85+(n-.5)*.9+(n2-.5)*.35+bay(x,y)*.2;
      b.fillStyle=P.grass[cl(Math.floor(v*P.grass.length),0,P.grass.length-1)];b.fillRect(x,y,1,1);
    }
    // trilha
    if(cfg.trilha!==false&&hor>4){
      for(let y=hor;y<H;y++){const t=(y-hor)/(H-hor);if(t>.42)break;
        const xc=W*(.04+.30*Math.pow(t,1.35))+Math.sin(t*6)*W*.02,hw=1+t*W*.06*(1-t*1.4);
        for(let x=Math.floor(xc-hw-1);x<=xc+hw+1;x++){if(x<0||x>=W)continue;const d=Math.abs(x-xc)/Math.max(1,hw);
          if(d<1-.35*hash(x,y)){b.fillStyle=P.path[cl(Math.floor(d*2+bay(x,y)+.3),0,2)];b.fillRect(x,y,1,1);}}}
    }
    // trevos na frente
    for(let y=Math.round(H*.86);y<H;y++)for(let x=0;x<W;x++){const n=vn(x/2.6,y/2.6);if(n>.56){b.fillStyle=P.clover[cl(Math.floor((n-.56)*9+bay(x,y)),0,2)];b.fillRect(x,y,1,1);}}
    if(P.flores)for(let i=0;i<W*(H-hor)/(ESTACAO==='primavera'?90:140);i++){const x=Math.round(hash(i,61)*W),y=Math.round(hor+4+hash(i,62)*(H-hor-4));b.fillStyle=P.flores[Math.floor(hash(i,63)*P.flores.length)];b.fillRect(x,y,1,1);if(ESTACAO==='primavera'&&hash(i,64)>.6)b.fillRect(x+1,y,1,1);}
    // árvore pequena ao fundo
    if(hor>8&&cfg.arvorePeq!==false&&!(port&&cfg.calma)){const ax=Math.round(W*(cfg.arvore==='esq'?.9:.09)),ah=Math.round(H*.09);
      b.fillStyle=P.trunk[1];b.fillRect(ax,hor-ah,2,ah+1);
      const r=Math.max(4,W*.035);blobs(b,W,H,[{x:ax,y:hor-ah-r*.4,r},{x:ax-r*.8,y:hor-ah+r*.2,r:r*.75},{x:ax+r*.8,y:hor-ah+r*.15,r:r*.8}],P.leaf);}
    // árvore grande: tronco
    copaA=off(W,H);copaB=off(W,H);
    if(cfg.arvore){
      const dir=cfg.arvore==='esq';const tw=Math.max(5,Math.round(W*.055));const tx=Math.round(dir?W*(port&&cfg.calma?-.035:.1):W*.82);const base=Math.round(Math.min(H-2,hor+H*.12));
      for(let y=0;y<=base;y++){const flare=y>base-8?Math.round((y-(base-8))*.9):0;
        for(let x=tx-flare;x<tx+tw+flare;x++){const u=(x-tx+flare)/(tw+2*flare);let v=.85-u*.9+(vn(x/1.5,y/6)-.5)*.6+bay(x,y)*.2;if(dir)v=.15+u*.7+(vn(x/1.5,y/6)-.5)*.6;
          b.fillStyle=P.trunk[cl(Math.floor(v*4),0,3)];b.fillRect(x,y,1,1);}}
      // galho (no celular sai da frente do texto)
      if(!(port&&cfg.calma)){
      const gy=Math.round(H*.4),gl=Math.round(W*.1),gs=dir?1:-1,gx=dir?tx+tw:tx;
      for(let i=0;i<gl;i++){const y=gy-Math.round(i*.25);b.fillStyle=P.trunk[2];b.fillRect(gx+gs*i,y,1,2);b.fillStyle=P.trunk[0];b.fillRect(gx+gs*i,y+2,1,1);}
      anc.galho={x:gx+gs*(gl-3),y:gy-Math.round((gl-3)*.25)};}
      // flores na base
      if(ESTACAO!=='inverno'&&ESTACAO!=='outono')for(let i=0;i<40;i++){const x=Math.round(tx+(hash(i,1)-.5)*W*.35),y=Math.round(base-2+hash(i,2)*H*.08);if(y<H){b.fillStyle=hash(i,3)>.5?'#e04b4b':'#f6f1e4';if(MODO==='noite')b.fillStyle=hash(i,3)>.5?'#6b2a2a':'#8c887a';b.fillRect(x,y,1,1);}}
      // copa
      anc.copa={x:tx+tw*.5,r:Math.max(10,W<H?W*.17:Math.min(W*(dir?.09:.11),H*.2))};
      const cx=tx+tw*.5,R=Math.max(10,W<H?W*.17:Math.min(W*(dir?.09:.11),H*.2));const ca=[],cb=[],sg=dir?1:-1;
      for(let i=0;i<11;i++){const a=hash(i,11)*Math.PI*2,d=hash(i,12)*R*1.5;ca.push({x:cx+Math.cos(a)*d*1.3+sg*R*.3,y:R*.3+Math.sin(a)*d*.55,r:R*(.55+hash(i,13)*.45)});}
      for(let i=0;i<8;i++){const a=hash(i,21)*Math.PI*2,d=hash(i,22)*R*1.2;cb.push({x:cx+Math.cos(a)*d*1.3-sg*R*.1,y:R*1.05+Math.sin(a)*d*.5,r:R*(.45+hash(i,23)*.4)});}
      if(!dir){ca.push({x:cx+R*1.6,y:R*.2,r:R*.9},{x:cx+R*.6,y:-R*.2,r:R});cb.push({x:cx-R*1.1,y:R*1.2,r:R*.7},{x:cx+R*1.3,y:R*1.1,r:R*.75});}
      const Pd={...P.leaf};blobs(copaA.getContext('2d'),W,H,ca,P.leaf.slice(0,4));blobs(copaB.getContext('2d'),W,H,cb,P.leaf);
    }
    // nuvens
    nuvens=[];const nn=(cfg.nuvens??(MODO==='noite'?3:5))+(coberto()&&cfg.nuvens!==0?(TEMPO==='nublado'?5:7):0);
    for(let i=0;i<nn;i++){const w=Math.round(W*(.14+hash(i,31)*.14)),h=Math.round(w*.45),c=off(w+2,h+2);const cs=[];
      for(let k=0;k<6;k++)cs.push({x:w*(.15+k*.14)+(hash(i,k)-.5)*w*.1,y:h*(.62-Math.sin(k/5*Math.PI)*.32),r:h*(.28+Math.sin(k/5*Math.PI)*.22)});
      blobs(c.getContext('2d'),w+2,h+2,cs,P.cloud,{cloud:1,jag:.08});
      nuvens.push({c,x:hash(i,32)*W*1.2-W*.1,y:Math.round(port&&cfg.calma?H*(.02+hash(i,33)*.08):hor*(.06+hash(i,33)*.45)),v:.6+hash(i,34)*1.2,z:.5+hash(i,35)});}
    // tufos de grama
    tufos=[];const nt=Math.round(W*(H-hor)/18);
    for(let i=0;i<nt;i++){const y=Math.round(hor+3+hash(i,41)*(H-hor-3));const t=(y-hor)/(H-hor);tufos.push({x:Math.round(hash(i,42)*W),y,h:1+Math.round(t*3+hash(i,43)),c:P.grass[t<.5?4:3]});}
    vagalumes=[];for(let i=0;i<26;i++){const v={x:hash(i,51)*W,y:hor*.5+hash(i,52)*(H-hor*.5),f:hash(i,53)*6};if(!calma(v.x,v.y))vagalumes.push(v);}
    // âncora do notebook
    anc.lap=null;if(cfg.note&&!(port&&cfg.calma)){anc.lap={x:Math.round(W*(port?(cfg.lapXc??.36):(cfg.lapX??.52))),y:Math.round(H*(port?(cfg.lapYc??.8):(cfg.lapY??.73))),w:Math.max(26,Math.round(W*(port?.3:(cfg.lapW??.14))))};}
    montaBichos();
  }

  /* ---------- oceano ---------- */
  let algas=[],cardumes=[],M=null;
  function montaMar(b,P){
    const {W,H}=S;M=mar();anc.lap=null;anc.galho=null;copaA=copaB=null;tufos=[];nuvens=[];vagalumes=[];algas=[];cardumes=[];
    const raso=cfg.hor===0,sup=cfg.calma?Math.round(H*(S.port?.075:.1)):-1,chao=raso?0:Math.round(H*(cfg.calma&&S.port?.9:.84));S.sup=sup;S.chao=chao;
    if(sup>0)for(let y=0;y<sup+3;y++)for(let x=0;x<W;x++){const i=cl(Math.floor(y/sup*3+1.5+bay(x,y)*.7),0,P.sky.length-1);b.fillStyle=P.sky[i];b.fillRect(x,y,1,1);if(P.star&&hash(x,y)>.985){b.fillStyle=P.star;b.fillRect(x,y,1,1);}}
    if(sup>0&&!coberto()){const r=Math.max(3,Math.round(W*.014)),ax=Math.round(W*.84),ay=Math.round(sup*.5);b.fillStyle=P.star?'#f3ead2':'#ffe9a0';for(let y=-r;y<=r;y++)for(let x=-r;x<=r;x++)if(x*x+y*y<=r*r)b.fillRect(ax+x,ay+y,1,1);}
    const y0=Math.max(0,sup);
    for(let y=y0;y<H;y++)for(let x=0;x<W;x++){const t=(y-y0)/Math.max(1,H-y0);
      const i=cl(Math.floor(t*5.2+bay(x,y)*.8+(vn(x/14,y/9)-.5)*.5),0,4);b.fillStyle=M.agua[i];b.fillRect(x,y,1,1);
      if(MODO==='dia'&&!raso&&!coberto()){const raio=vn((x+y*.55)/9,3);if(raio>.66&&(raio-.66)*2.4*(1-t*1.3)>bay(x,y)+.5){b.fillStyle=mix(M.agua[i],'#ffffff',.22);b.fillRect(x,y,1,1);}}}
    // rochas ao fundo e areia
    if(!raso)for(let x=0;x<W;x++){const h=chao-Math.round(H*(.03+.13*Math.pow(vn(x/19,4),2))+2*vn(x/3,8));for(let y=h;y<chao+4;y++){b.fillStyle=mix(M.agua[4],MODO==='dia'?'#062b4a':'#02060c',(y-h)<2?.18:.38);b.fillRect(x,y,1,1);}}
    for(let x=0;x<W;x++){const h=raso?0:chao+Math.round(3*vn(x/17,2));for(let y=h;y<H;y++){const t=(y-h)/Math.max(1,H-h),v=.95-t*.6+(vn(x/6,y/2)-.5)*.8+bay(x,y)*.25;b.fillStyle=M.areia[cl(Math.floor(v*4),0,3)];b.fillRect(x,y,1,1);}}
    // corais
    const nc=Math.round(W/(raso?16:13));
    for(let i=0;i<nc;i++){const x=Math.round((i+hash(i,71))*W/nc),y=raso?Math.round(H*(.45+.4*hash(i,72))):Math.round(chao+3+hash(i,72)*(H-chao)*.55),cor=M.coral[Math.floor(hash(i,73)*4)],esc=mix(cor,'#0a1a2c',.35),h=raso?4+Math.round(hash(i,75)*5):5+Math.round(hash(i,75)*H*.05),tp=hash(i,74);
      const p=(xx,yy,c)=>{b.fillStyle=c;b.fillRect(Math.round(xx),Math.round(yy),1,1);};
      if(tp<.4){for(let g=-2;g<=2;g++)for(let k=0;k<h-Math.abs(g);k++){const dx=g*Math.min(1,k/(h*.4))*1.6;p(x+dx,y-k,cor);p(x+dx+1,y-k,esc);}}
      else if(tp<.7){const r=h*.6;for(let yy=0;yy<=r;yy++)for(let xx=-r;xx<=r;xx++)if(xx*xx+yy*yy<=r*r&&((xx+yy)%3!==0||yy<1))p(x+xx,y-yy,xx>r*.3?esc:cor);}
      else{for(let g=0;g<3;g++){const hh=h-g*2;for(let k=0;k<hh;k++){p(x+g*3,y-k,cor);p(x+g*3+1,y-k,esc);}p(x+g*3,y-hh,mix(cor,'#ffffff',.4));}}}
    if(!raso){const na=Math.round(W/(S.port?16:11));for(let i=0;i<na;i++){const u=(i+hash(i,81))/na;const bordas=Math.abs(u-.5)*2;algas.push({x:Math.round(u*W),y:Math.round(chao+4+hash(i,82)*(H-chao)*.4),h:Math.round(H*(.05+.3*bordas*bordas*hash(i,83)+.05*hash(i,84))),f:hash(i,85)*6,c:M.alga[Math.floor(hash(i,86)*3)]});}
      if(S.port&&cfg.calma)algas=algas.map(a=>({...a,h:Math.min(a.h,Math.round(H*.05))}));
      const cp=['#f2c14e','#ff8a5c','#d8e6f2'];for(let i=0;i<3;i++)cardumes.push({y:cfg.calma&&S.port?chao-H*.02*i-3:H*(.26+.2*i),v:(4+hash(i,91)*5)*(i%2?-1:1),x:hash(i,92)*W,c:MODO==='noite'?mix(cp[i],'#050d18',.45):cp[i],n:5+Math.round(hash(i,93)*4)});}
  }
  function quadroMar(c,t){
    const {W,H,sup,chao}=S;
    if(sup>0){const cr=mix(M.agua[0],'#ffffff',MODO==='dia'?.55:.2);
      for(let x=0;x<W;x++){const y=sup+Math.round(Math.sin(x*.11+t*1.1)*.9+Math.sin(x*.043-t*.7)*.9);c.fillStyle=M.agua[0];c.fillRect(x,y,1,4);c.fillStyle=cr;c.fillRect(x,y,1,1);}
      const G=ESTACAO;for(let i=0;i<(G==='inverno'?7:12);i++){const w=G==='inverno'?8+Math.round(hash(i,95)*14):2,x=Math.round(((hash(i,96)*W+t*(1+hash(i,97)))%(W+40))-20),y=sup+Math.round(Math.sin(x*.11+t*1.1)*.9);
        if(G==='inverno'){c.fillStyle=MODO==='dia'?'#ffffff':'#8fa8bd';c.fillRect(x,y-2,w,2);c.fillStyle=MODO==='dia'?'#bfe0ee':'#4f6b84';c.fillRect(x+1,y,w-2,2);}
        else if(pal().cai){const f=pal().cai;c.fillStyle=f[i%f.length];c.fillRect(x,y-1,w,1);}}}
    for(const g of cardumes)for(let k=0;k<g.n;k++){const d=g.v<0?-1:1,x=((g.x+t*g.v+hash(k,98)*26)%(W+60)+W+60)%(W+60)-30,y=Math.round(g.y+hash(k,99)*14+Math.sin(t*1.5+k)*1.2),X=Math.round(x),r=Math.floor(t*5+k)%2;
      if(noMeio(X,y)&&!S.port)c.globalAlpha=.3;c.fillStyle=g.c;c.fillRect(X,y,3,1);c.fillRect(X+(d>0?0:1),y+1,2,1);c.fillRect(X+(d>0?-1:3),y-r,1,2);c.globalAlpha=1;}
    for(const a of algas)for(let k=0;k<a.h;k++){const s=Math.sin(t*1.1+a.f+k*.22)*(k/a.h)*2.6,x=Math.round(a.x+s);c.fillStyle=a.c;c.fillRect(x,a.y-k,1,1);if(k%4===1)c.fillRect(x+1,a.y-k,2,1);if(k%4===3)c.fillRect(x-2,a.y-k,2,1);}
    const topo=Math.max(sup+3,0);for(let i=0;i<34;i++){const v=5+hash(i,101)*7,alt=Math.max(1,H-topo),y=Math.round(H-((hash(i,102)*alt+t*v)%alt)),x=Math.round(hash(i,103)*W+Math.sin(t*1.4+i)*1.6);if(S.calma(x,y)||noMeio(x,y))continue;const g=hash(i,104)>.6;
      c.fillStyle=MODO==='dia'?'rgba(235,250,255,.75)':'rgba(150,205,225,.4)';if(g){c.fillRect(x,y-1,2,1);c.fillRect(x-1,y,1,2);c.fillRect(x+2,y,1,2);c.fillRect(x,y+2,2,1);}else c.fillRect(x,y,1,1);}
    // de noite, o plâncton brilha
    if(MODO==='noite')for(let i=0;i<44;i++){const a=(Math.sin(t*1.8+i*2.3)+1)/2;if(a<.4)continue;const x=Math.round(hash(i,111)*W+Math.sin(t*.4+i)*5),y=Math.round(topo+hash(i,112)*(H-topo));if(S.calma(x,y)||noMeio(x,y))continue;c.fillStyle=`rgba(90,220,230,${a*.22})`;c.fillRect(x-1,y-1,3,3);c.fillStyle=`rgba(170,255,245,${a})`;c.fillRect(x,y,1,1);}
  }

  /* ---------- mascotes em pixel ---------- */
  const noMeio=(x,y)=>cfg.calma&&x>S.W*.2&&x<S.W*.8&&y>S.H*.17&&y<S.H*.8;
  const ELENCO={
   floresta:{chao:{primavera:['esquilo','capivara','raposa','garca','elefante','castor','guaxinim','bisao','lince'],verao:['capivara','raposa','elefante','esquilo','garca','bisao','castor','guaxinim','lince'],outono:['guaxinim','esquilo','raposa','castor','bisao','lince','capivara','elefante','garca'],inverno:['pinguimpe','raposa','lince','bisao','guaxinim','pinguimpe','castor','esquilo']},
    ar:{primavera:['morpho','abelha','tentilhao','morpho','coruja'],verao:['abelha','tentilhao','morpho','corvo','coruja'],outono:['corvo','tentilhao','coruja'],inverno:['coruja','corvo','tentilhao']}},
   oceano:{chao:['eremita'],nado:['orca','polvo','pinguim','nautilo'],nadoFrio:['pinguim','orca','pinguim','polvo','nautilo'],ar:['trintareis'],boia:['lontra']}};
  let bichos=[],filas={};
  /* dobra o desenho arredondando os cantos (Scale2x), para o bicho crescer com pixels do mesmo tamanho */
  function dobra(r){const w=Math.max(...r.map(l=>l.length)),p=(x,y)=>(r[y]&&r[y][x])||'.',o=[];
    r.forEach((_,y)=>{let u='',d='';for(let x=0;x<w;x++){const e=p(x,y),a=p(x,y-1),b=p(x+1,y),c=p(x-1,y),f=p(x,y+1);
      u+=(c===a&&c!==f&&a!==b?a:e)+(a===b&&a!==c&&b!==f?b:e);d+=(f===c&&f!==b&&c!==a?c:e)+(b===f&&b!==a&&f!==c?f:e);}o.push(u,d);});return o;}
  const folhas=new Map();
  function folha(n,f,esq){const id=n+f+esq+MODO+FESTA;if(folhas.has(id))return folhas.get(id);const s=CF_BICHOS[n],r0=f?[...s.a.slice(0,s.a.length-s.b.length),...s.b]:s.a,r1=s.jeito==='anda'?comChapeu(r0):r0,r=s.grande?dobra(r1):r1,w=Math.max(...r.map(l=>l.length)),c=off(w,r.length),x=c.getContext('2d');
    r.forEach((l,j)=>[...l].forEach((q,i)=>{if(q==='.')return;const cor=s.cores[q]||CORCHAPEU[q];x.fillStyle=MODO==='noite'?mix(cor,'#0a1420',.26):cor;x.fillRect(esq?w-1-i:i,j,1,1);}));folhas.set(id,c);return c;}
  function proximo(b){const l=filas[b.tipo];b.n=l.lista[l.i++%l.lista.length];}
  function montaBichos(){
    bichos=[];filas={};if(!window.CF_BICHOS||!cfg.bichos)return;const {W,H,hor}=S,cel=S.port,d=cfg.bichos;
    const E=ELENCO[LUGAR];const add=(tipo,lista,ys)=>{filas[tipo]={lista,i:cfg.desloc||0};ys.forEach((y,i)=>{const b={tipo,y,dir:hash(i+tipo.length,121+(cfg.desloc||0))>.5?1:-1,x:W*((i+.5+(hash(i,122)-.5)*.6)/ys.length),f:hash(i,123)*6};proximo(b);bichos.push(b);});};
    if(LUGAR==='floresta'){if(hor<=4)return;
      add('chao',E.chao[ESTACAO],cfg.calma&&cel?[H*.9,H*.935]:cel?[hor+(H-hor)*.3,hor+(H-hor)*.62]:[.2,.36,.52,.68].slice(0,d).map(k=>hor+(H-hor)*k));
      add('ar',molhado()?E.ar[ESTACAO].filter(n=>n!=='abelha'&&n!=='morpho'):E.ar[ESTACAO],cfg.calma&&cel?[H*.1]:[hor*.3,hor*.5,hor*.68]);
    }else{const chao=S.chao;if(!chao)return;
      add('chao',E.chao,[cfg.calma&&cel?H*.935:chao+(H-chao)*.42]);
      add('nado',ESTACAO==='inverno'?E.nadoFrio:E.nado,cfg.calma&&cel?[H*.885]:cel?[H*.3,H*.6]:[H*.3,H*.48,H*.62,H*.75].slice(0,d));
      if(S.sup>0){add('ar',E.ar,[S.sup*.72]);add('boia',E.boia,[S.sup+3]);}}
    bichos.sort((a,b)=>a.y-b.y);
  }
  let tAnt=0;
  function quadroBichos(c,t){
    const dt=reduz?0:cl(t-tAnt,0,.1);tAnt=t;const {W}=S;
    for(const b of bichos){const s=CF_BICHOS[b.n],v=s.v||6,w=s.a[0].length*(s.grande?2:1);b.x+=b.dir*v*dt;
      if(b.x>W+30||b.x<-30-w){proximo(b);b.dir=hash(t,b.f)>.5?1:-1;b.x=b.dir>0?-CF_BICHOS[b.n].a[0].length*(CF_BICHOS[b.n].grande?2:1):W+2;continue;}
      const f=s.b&&!reduz&&Math.floor(t*(s.jeito==='voa'?6:s.jeito==='anda'?Math.max(2,v*.55):2.2)+b.f)%2,im=folha(b.n,f?1:0,b.dir<0),x=Math.round(b.x);
      let y=b.y;if(s.jeito==='voa')y+=Math.sin(t*1.3+b.f)*4-im.height/2;else if(s.jeito==='nada')y+=Math.sin(t*.9+b.f)*3-im.height/2;else if(s.jeito==='boia')y+=Math.sin(b.x*.11+t*1.1)-im.height;else y-=im.height;y=Math.round(y);
      if(s.jeito==='anda'){c.fillStyle='rgba(0,0,0,.2)';c.fillRect(x+1,y+im.height-1,im.width-3,2);}
      if(cfg.calma&&!S.port&&noMeio(x+w/2,y+im.height/2)&&s.jeito!=='anda')c.globalAlpha=.4;c.drawImage(im,x,y);c.globalAlpha=1;}
    // a aranha desce pelo fio, do galho
    if(anc.galho&&cfg.calma&&ESTACAO!=='inverno'){const im=folha('aranha',0,false),gx=anc.galho.x-5,y=Math.round(anc.galho.y+9+Math.sin(t*.5)*6);c.fillStyle='rgba(240,240,250,.5)';c.fillRect(gx,anc.galho.y+2,1,y-anc.galho.y-2);c.drawImage(im,gx-6,y);}
  }
  /* chuva (no inverno do cenário ela vira neve) e raios da tempestade */
  function chuva(c,t){
    if(!molhado())return;const {W,H,hor}=S,fim=S.mar?S.sup:H;if(S.mar?S.sup<=0:hor<=4)return;
    const forte=TEMPO==='tempestade',leve=TEMPO==='garoa',noite=MODO==='noite';
    if(!(ESTACAO==='inverno'&&!S.mar)){
      const n=Math.round(W*fim/(leve?620:forte?170:260)),comp=leve?2:forte?6:4,vy=leve?55:forte?150:105,inc=leve?.08:forte?.42:.2;
      for(let i=0;i<n;i++){const v=vy*(.8+hash(i,141)*.4),y=(hash(i,142)*(fim+comp)+t*v)%(fim+comp),x=((hash(i,143)*W-y*inc)%W+W)%W,X=Math.round(x),Y=Math.round(y);if(S.calma(X,Y))continue;
        c.fillStyle=noite?'rgba(150,180,210,'+(leve?.35:.45)+')':'rgba(222,236,247,'+(leve?.5:.62)+')';if(noMeio(X,Y))c.globalAlpha=.4;
        for(let k=0;k<comp&&Y-k>=0&&Y-k<fim;k++)c.fillRect(Math.round(x+k*inc),Y-k,1,1);c.globalAlpha=1;}
      // respingos no chão ou na água
      const m=Math.round(W/(leve?14:6));for(let i=0;i<m;i++){const q=Math.floor(t*5+hash(i,144)*5),x=Math.round(hash(i,q%97+150)*W),y=S.mar?fim:Math.round(hor+3+hash(i,q%89+260)*(H-hor-3));if(S.calma(x,y))continue;
        c.fillStyle=noite?'rgba(150,180,210,.5)':'rgba(235,244,250,.75)';c.fillRect(x-1,y,1,1);c.fillRect(x+1,y,1,1);if(q%2)c.fillRect(x,y-1,1,1);}}
    // um raio a cada 9 segundos, com clarão suave; nunca pisca em sequência
    if(forte&&!reduz){const ci=Math.floor(t/9),d=t-ci*9-hash(ci,171)*4-1;if(d>0&&d<.45){c.fillStyle='rgba(225,235,255,'+(.22*(1-d/.45))+')';c.fillRect(0,0,W,S.mar?H:hor);
      if(d<.28){const lim=S.mar?S.sup:hor;let x=W*(hash(ci,172)>.5?.86+hash(ci,173)*.1:.03+hash(ci,173)*.13);if(S.port)x=W*(.3+hash(ci,173)*.5);const base=S.port&&cfg.calma?H*.14:lim;c.fillStyle='#fff7d6';
        for(let y=0;y<base;y++){x+=(hash(Math.floor(y/3),ci+180)-.5)*2.4;c.fillRect(Math.round(x),y,y<base*.5?2:1,1);}}}}
  }
  /* ---------- festas do ano ---------- */
  const noite=c=>MODO==='noite'?mix(c,'#0a1420',.2):c;
  function ponto(c,x,y,cor,w=1,h=1){c.fillStyle=cor;c.fillRect(Math.round(x),Math.round(y),w,h);}
  function lugarFesta(){const {W,H,hor}=S;if(!S.mar&&hor<=4||S.mar&&!S.chao)return null;const cel=S.port,ch=S.mar?S.chao:hor;
    return cfg.calma&&cel?{x:W*.87,y:H*.935,k:.5}:cfg.calma?{x:W*.243,y:S.mar?ch+(H-ch)*.35:ch+(H-ch)*.38,k:1}:{x:W*(cel?.5:.42),y:ch+(H-ch)*.4,k:cel?.8:1.1};}
  function pinheiro(c,t,L){const h=Math.round(40*L.k),x=Math.round(L.x),y=Math.round(L.y),tr=Math.max(3,Math.round(h*.12)),alt=h-tr,nv=ESTACAO==='inverno'&&!S.mar;
    ponto(c,x-1,y-tr,noite('#6b4527'),3,tr);
    for(let j=0;j<alt;j++){const u=j/alt,and=(u*3)%1,lg=Math.round((u*.62+and*.38*(.35+u*.65))*h*.36);
      for(let i=-lg;i<=lg;i++){const v=hash(x+i,j*3)+(i<0?.25:-.15);ponto(c,x+i,y-h+j,noite(nv&&and>.8?'#eef6fb':v>.8?'#3f9a4e':v>.35?'#2a7a3c':'#1c5a2e'));}
      if(j>3&&j%4===2)for(let i=-lg+1;i<lg;i+=4){const q=Math.floor(t*1.6+i*.7+j)%3,cor=CORES[Math.abs(i+j)%5];if(q===0&&!reduz){c.globalAlpha=.3;ponto(c,x+i-1,y-h+j-1,cor,3,3);c.globalAlpha=1;}ponto(c,x+i,y-h+j,q===0?mix(cor,'#ffffff',.45):cor);}}
    const e='#ffd75e';ponto(c,x-2,y-h-2,e,5,1);ponto(c,x-1,y-h-3,e,3,3);ponto(c,x,y-h-5,e,1,6);
    const pr=[[-.36,.17,'#d8322b','#ffe08a'],[.2,.2,'#3f6fd8','#ffffff'],[.42,.13,'#8a4fc0','#ffd75e']];for(const [dx,q,a,b] of pr){const w=Math.max(4,Math.round(h*q)),g=Math.max(3,Math.round(w*.75)),px=x+Math.round(dx*h);ponto(c,px,y-g+1,noite(a),w,g);ponto(c,px+(w>>1),y-g+1,noite(b),1,g);ponto(c,px+(w>>1)-1,y-g,noite(b),3,1);}}
  function pisca(c,t){const o=anc.copa;if(!o||S.mar||S.port&&cfg.calma)return;for(let i=0;i<26;i++){const a=hash(i,201)*6.28,d=Math.sqrt(hash(i,202)),x=o.x+Math.cos(a)*d*o.r*1.5,y=o.r*.75+Math.sin(a)*d*o.r*.75,cor=CORES[i%5],q=Math.sin(t*2+i*1.9)>.1;if(y<1)continue;if(q){c.globalAlpha=.3;ponto(c,x-1,y-1,cor,3,3);c.globalAlpha=1;}ponto(c,x,y,q?mix(cor,'#ffffff',.4):mix(cor,'#101010',.35));}}
  function bandeirinhas(c,t){const {W,H}=S,cel=S.port,y0=Math.round(H*(cfg.calma?(cel?.092:.118):.24)),vao=cel?W/2:W/4,sag=cel?4:6;
    for(let x=0;x<W;x++){const u=(x%vao)/vao,y=y0+Math.round(Math.sin(u*Math.PI)*sag);ponto(c,x,y,noite('#e9dfc6'));
      const k=Math.floor(x/7),m=x%7;if(m<5){const s1=!reduz&&Math.sin(t*1.8+k*.6)>.5?1:0,cor=noite(CORES[(k*7+Math.floor(k/5))%6]),alt=m===2?4:m===1||m===3?5:6;ponto(c,x+s1*(m>2?1:0),y+1,cor,1,FESTA==='junina'?alt:Math.max(1,5-Math.abs(m-2)*2));}}}
  function fogueira(c,t,L){const k=L.k,x=Math.round(L.x),y=Math.round(L.y),w=Math.round(9*k),h=Math.round(20*k);
    const br=Math.round(30*k),lu=MODO==='noite'?.5:.18;c.fillStyle='rgba(255,170,70,.55)';for(let j=-br;j<=br*.4;j++)for(let i=-br;i<=br;i++){const d=Math.hypot(i,j*(j>0?2.4:1))/br;if(d<1&&(1-d)*lu>bay(x+i,y+j)+.5)c.fillRect(x+i,y+j,1,1);}
    for(let i=-w;i<=w;i++){const m=1-Math.abs(i)/(w+1),a=h*m*(.65+.5*vn(i*.4+3,t*(reduz?0:3.2)));for(let j=0;j<a;j++){const u=j/a;ponto(c,x+i,y-3-j,u<.25&&m>.5?'#fff3b0':u<.5?'#ffc93d':u<.78?'#f58a2a':'#dd4a22');}}
    for(let i=-w-2;i<=w+2;i++){ponto(c,x+i,y-2+Math.round(i*.18),noite('#6b4527'),1,2);ponto(c,x+i,y-2-Math.round(i*.18),noite('#4c2f1a'),1,2);}
    if(!reduz)for(let i=0;i<9;i++){const v=(t*.5+hash(i,211))%1;ponto(c,x+(hash(i,212)-.5)*w*2.4+Math.sin(t*2+i)*2,y-h*.6-v*h*1.4,'rgba(255,190,80,'+(1-v)+')');}}
  function tambor(c,t,L){const k=L.k,b=reduz?0:Math.abs(Math.sin(t*4.6))>.8?1:0,w=Math.round(20*k),h=Math.round(16*k),x=Math.round(L.x-w/2),y=Math.round(L.y-h-b);
    for(let i=0;i<w;i++){const u=Math.abs(i/(w-1)*2-1),f=Math.round((1-Math.sqrt(1-u*u))*2.5);for(let j=0;j<h;j++){const z=(i+(j%8<4?j%8:8-j%8))%8;ponto(c,x+i,y+j-f,noite(j<2||j>h-3?'#f5b83d':z<2?'#f6f1e4':i<w*.35?'#3fae6a':'#2a8a50'));}ponto(c,x+i,y-1-f,noite('#fbf6ea'),1,2);}
    ponto(c,x+w*.2,y-6*k-(b?0:3),noite('#c99a5a'),1,5);ponto(c,x+w*.2-1,y-3*k-(b?-1:3),'#fff',3,2);ponto(c,x+w*.7,y-6*k-(b?3:0),noite('#c99a5a'),1,5);ponto(c,x+w*.7-1,y-3*k-(b?3:-1),'#fff',3,2);
    for(let i=0;i<3;i++){const v=reduz?.4:(t*.35+i/3)%1,nx=x+w*(.1+i*.4)+Math.sin(t*2+i)*3,ny=y-8*k-v*22*k;c.globalAlpha=1-v;ponto(c,nx,ny,CORES[i],2,2);ponto(c,nx+1,ny-4,CORES[i],1,5);ponto(c,nx+2,ny-4,CORES[i],2,1);c.globalAlpha=1;}}
  function serpentinas(c,t){const {W,H}=S;if(S.port&&cfg.calma)return;[.015,.045,.2,.835,.93,.98].forEach((u,i)=>{const n=Math.round(H*(.18+.16*hash(i,221)));for(let j=0;j<n;j++)ponto(c,W*u+Math.sin(j*.42+i)*3+Math.sin(t*1.2+j*.06+i)*j*.05,j,noite(j%6<3?CORES[i%5]:mix(CORES[i%5],'#ffffff',.35)),2,1);});}
  function confete(c,t){const {W,H}=S,n=Math.min(130,Math.round(W*H/600));for(let i=0;i<n;i++){const x=Math.round(((hash(i,231)*W+Math.sin(t*1.1+i)*6)%W+W)%W),y=Math.round((hash(i,232)*H+t*(7+hash(i,233)*9))%H);if(S.calma(x,y))continue;if(noMeio(x,y))c.globalAlpha=.4;ponto(c,x,y,noite(CORES[i%6]),1+(Math.floor(t*4+i)%2),1);c.globalAlpha=1;}}
  function bexigas(c,t,L){const k=L.k;[[-16,0],[14,1],[-22,2]].forEach(([dx,i])=>{const x=L.x+dx*k+Math.sin(t*.9+i*2)*1.5,y=L.y-(28+i*4)*k+Math.sin(t*1.1+i)*2,r=Math.max(2,4*k),cor=noite([CORES[0],CORES[3],CORES[1]][i]);
    for(let j=0;j<16*k;j++)ponto(c,x+Math.sin(j*.4+t)*.8,y+r+j,noite('#e9dfc6'));for(let b=-r-1;b<=r+1;b++)for(let a=-r;a<=r;a++)if(a*a/(r*r)+b*b/((r+1)*(r+1))<=1)ponto(c,x+a,y+b,a<-r*.2&&b<-r*.2&&a>-r*.7?mix(cor,'#ffffff',.55):cor);});}
  /* a vela é a idade da Code Fauna */
  const ALG=['75557','26227','71747','71717','55711','74717','74757','71122','75757','75717'];
  function velaNumero(c,t,x,base,z){const n=String(anosFauna()),w=n.length*4*z-z,x0=x-(w>>1);
    [...n].forEach((d,k)=>{const dx=x0+k*4*z,m=[];[...ALG[d]].forEach((l,j)=>{for(let i=0;i<3;i++)if(+l>>(2-i)&1)m.push([dx+i*z,base-(5-j)*z]);});
      for(const [a,b] of m)ponto(c,a-1,b-1,'#5a1f3d',z+2,z+2);for(const [a,b] of m)ponto(c,a,b,'#ffd75e',z,z);
      const f=!reduz&&Math.sin(t*9+k*2)>0?1:0,vx=dx+z,vy=base-5*z-2;c.globalAlpha=.35;ponto(c,vx-1,vy-3,'#ffd75e',z+2,3);c.globalAlpha=1;ponto(c,vx,vy-2-f,'#fff3b0',z,2+f);});}
  function bolo(c,t,L){const k=L.k*(L.k>.6?1.3:1),x=Math.round(L.x),y=Math.round(L.y),w=Math.round(11*k),h=Math.max(3,Math.round(6*k));
    ponto(c,x-w-2,y,noite('#5c4a72'),w*2+5,1);ponto(c,x-w,y-h,noite('#ee4f8f'),w*2+1,h);ponto(c,x-w,y-h,noite('#fff6ea'),w*2+1,2);for(let i=-w;i<=w;i+=3)ponto(c,x+i,y-h+2,noite('#fff6ea'),1,1+Math.round(hash(i,241)*k));
    const w2=Math.round(w*.62);ponto(c,x-w2,y-h*2,noite('#6b35c9'),w2*2+1,h);ponto(c,x-w2,y-h*2,noite('#fff6ea'),w2*2+1,2);for(let i=-w2+1;i<w2;i+=3)ponto(c,x+i,y-h-2,CORES[Math.abs(i)%5]);
    if(FESTA==='fauna'){velaNumero(c,t,x,y-h*2,L.k>.6?2:1);return;}
    for(const i of [-1,0,1]){const vx=x+i*Math.max(2,Math.round(4*k)),vy=y-h*2;ponto(c,vx,vy-4,CORES[i+3],1,4);const f=!reduz&&Math.sin(t*9+i*2)>0?1:0;c.globalAlpha=.35;ponto(c,vx-1,vy-7,'#ffd75e',3,3);c.globalAlpha=1;ponto(c,vx,vy-6-f,'#fff3b0',1,2+f);}}
  function fogos(c,t){const {W,H,hor}=S,teto=S.mar?S.sup:cfg.calma&&S.port?H*.14:hor;if(teto<=4)return;const baixo=S.mar||cfg.calma&&S.port,n=baixo?4:9;
    for(let i=0;i<n;i++){const per=3.4+hash(i,251),q=t/per+hash(i,252),ci=Math.floor(q),d=(q-ci)*per,lado=hash(ci,i+253),x=W*(cfg.calma&&!S.port?.17+lado*.8:.06+lado*.88),y=teto*(baixo?.2+hash(ci,i+254)*.55:.12+hash(ci,i+254)*.5),cor=CORES[Math.floor(hash(ci,i+255)*5)],R=(baixo?8:18+hash(ci,i+256)*13),fraco=noMeio(x,y)?.5:1;
      if(d<.7){const v=d/.7;for(let k=0;k<5;k++)ponto(c,x,teto+(y-teto)*v+k,'rgba(255,220,150,'+(1-k/5)+')');continue;}
      const v=(d-.7)/1.9;if(v>=1)continue;const e=1-Math.pow(1-v,3),np=baixo?16:34;c.globalAlpha=(1-Math.pow(v,4))*fraco;
      for(let k=0;k<np;k++){const a=k/np*6.283+hash(ci,i)*2,r=R*e*(k%2?1:.62),px=x+Math.cos(a)*r,py=y+Math.sin(a)*r+v*v*6;ponto(c,px,py,v<.25?'#ffffff':k%2?cor:mix(cor,'#ffffff',.5));for(const z of [.88,.76])if(v<.75)ponto(c,x+Math.cos(a)*r*z,y+Math.sin(a)*r*z+v*v*5,cor);}c.globalAlpha=1;}}
  function festaFundo(c,t){if(FESTA==='anonovo')fogos(c,t);if(!FESTA)return;
    if(FESTA==='junina'||FESTA==='aniversario'||FESTA==='fauna'||FESTA==='carnaval')if(S.mar||S.hor>4)bandeirinhas(c,t);
    const L=lugarFesta();if(!L)return;
    if(FESTA==='natal')pinheiro(c,t,L);else if(FESTA==='junina'&&!S.mar)fogueira(c,t,L);else if(FESTA==='carnaval')tambor(c,t,L);else if(FESTA==='aniversario'||FESTA==='fauna'){bexigas(c,t,L);bolo(c,t,L);}}
  function festaFrente(c,t){if(FESTA==='natal'||FESTA==='fauna')pisca(c,t);else if(FESTA==='carnaval'&&(S.mar||S.hor>4)){serpentinas(c,t);confete(c,t);}}
  /* pétalas, folhas ou neve */
  function cai(c,t){const cs=pal().cai;if(!cs||S.mar||S.hor<=4)return;const {W,H}=S,nv=ESTACAO==='inverno',mais=nv?({garoa:1.5,chuva:2.4,tempestade:3.6}[TEMPO]||1):1,vento=nv&&TEMPO==='tempestade'?16:0,n=Math.min(150*mais,Math.round(W*H/(nv?420:1300)*mais));
    for(let i=0;i<n;i++){const vy=(nv?9+hash(i,131)*9:5+hash(i,131)*6)*(vento?1.8:1),vx=(nv?1.5:4)+vento,x=Math.round(((hash(i,132)*W+t*vx+Math.sin(t*(nv?.7:1.3)+i)*(nv?2:5))%W+W)%W),y=Math.round((hash(i,133)*H+t*vy)%H);if(S.calma(x,y))continue;
      c.fillStyle=cs[i%cs.length];if(noMeio(x,y))c.globalAlpha=.45;c.fillRect(x,y,nv?(hash(i,134)>.8?2:1):1+(Math.floor(t*3+i)%2),nv&&hash(i,134)>.8?2:1);c.globalAlpha=1;}}
  const CODIGO=[[['#e3c27a',5],['#cfe9ff',8]],[['#9fe0f0',3],['#ffffff',6],['#f2a7a7',4]],[['#7a8a80',9]],[['#e3c27a',3],['#b9d7a6',10]],[['#ffffff',4],['#9fe0f0',5]],[['#c9b8ff',7],['#ffffff',3]]];
  function notebook(c,t){
    const L=anc.lap;if(!L)return;const {x,y,w}=L,sh=Math.round(w*.62),bh=Math.max(4,Math.round(w*.2));
    // sombra
    c.fillStyle='rgba(0,0,0,.22)';for(let r=0;r<3;r++)c.fillRect(x-bh+r,y+bh+r,w+bh*2-r*2,1);
    // tela
    c.fillStyle='#2b2f34';c.fillRect(x,y-sh,w,sh);c.fillStyle='#3e434a';c.fillRect(x,y-sh,w,1);
    c.fillStyle=MODO==='noite'?'#0d1611':'#13241a';c.fillRect(x+2,y-sh+2,w-4,sh-4);
    // código sendo digitado
    const total=CODIGO.reduce((s,l)=>s+l.reduce((a,p)=>a+p[1]+1,0),0);let pr=reduz?total:((t*14)%(total+30));let ly=y-sh+4,cx0=x+4;
    for(const ln of CODIGO){let cx=cx0;for(const [cor,n] of ln){for(let k=0;k<n;k++){if(pr<=0)break;if(cx<x+w-3){c.fillStyle=cor;c.fillRect(cx,ly,1,1);}cx++;pr--;}cx++;pr--;}
      if(pr<=0){if(Math.floor(t*2)%2===0){c.fillStyle='#e3c27a';c.fillRect(Math.min(cx,x+w-4),ly-1,1,2);}break;}
      ly+=2;if(ly>y-3)break;}
    // base com teclado
    for(let r=0;r<bh;r++){const sx=Math.round(x-r*.7),ex=Math.round(x+w+r*.7);
      for(let xx=sx;xx<ex;xx++){let col=r===bh-1?'#6f757b':'#a9afb5';if(r>0&&r<bh-2&&xx>sx+2&&xx<ex-3&&((xx+r)%2===0))col='#7d838a';if(r===bh-2&&xx>x+w*.35&&xx<x+w*.65)col='#959ba1';c.fillStyle=col;c.fillRect(xx,y+r,1,1);}}
    // caderno
    const nx=x+w+bh+3,nw=Math.round(w*.38),nh=Math.max(3,Math.round(bh*.8));
    for(let r=0;r<nh;r++){const s=Math.round(nx-r*.6);c.fillStyle=r===nh-1?'#5a4021':'#8a6634';c.fillRect(s,y+bh-nh+r,nw,1);}
    c.fillStyle='#efe2bf';c.fillRect(Math.round(nx-nh*.6)+1,y+bh-1,nw-1,1);
    for(let k=0;k<4;k++){c.fillStyle='#d9d4c4';c.fillRect(nx+nw-1+(k%2),y+bh-nh+k,1,1);}
  }
  function borboleta(c,t,x,y){
    const ab=Math.floor(t*9)%2===0;const B='#3fa7ff',b2='#1f6fd6',d='#141826';
    const A=ab?["BB.BB","BBdBB",".bdb.",".b.b."]:[".BdB.",".bdb.","..d.."];
    A.forEach((row,j)=>[...row].forEach((ch,i)=>{if(ch==='.')return;c.fillStyle=ch==='B'?B:ch==='b'?b2:d;c.fillRect(Math.round(x)+i,Math.round(y)+j+(ab?0:1),1,1);}));
  }
  function cobra(c,t,yb){
    const {W}=S;const hx=reduz?W*.3:((t*5)%(W+50))-25;const cores=['#d8322b','#d8322b','#141414','#f2d64b','#141414'];
    for(let i=24;i>=0;i--){const x=Math.round(hx-i),y=Math.round(yb+Math.sin((hx-i)*.32-t*4)*1.6);c.fillStyle=cores[i%5];c.fillRect(x,y,1,2);}
    const y0=Math.round(yb+Math.sin(hx*.32-t*4)*1.6);c.fillStyle='#b82720';c.fillRect(Math.round(hx)+1,y0-1,2,3);c.fillStyle='#fff';c.fillRect(Math.round(hx)+2,y0-1,1,1);
    if(Math.floor(t*3)%3===0){c.fillStyle='#ff6b6b';c.fillRect(Math.round(hx)+3,y0+1,1,1);}
  }
  function passaro(c,t){
    const g=anc.galho;if(!g)return;const pulo=(t%2.8)<.18?1:0;const vira=Math.floor(t/5.6)%2;const x=g.x,y=g.y-3-pulo;
    const px=(i,j,col)=>{c.fillStyle=col;c.fillRect(vira?x+3-i:x+i,y+j,1,1);};
    px(1,0,'#6e4a2a');px(2,0,'#6e4a2a');px(3,0,'#f2c76b');px(0,1,'#5a3a20');px(1,1,'#e0954a');px(2,1,'#e0954a');px(3,1,'#6e4a2a');px(1,2,'#c87a3a');px(2,2,'#c87a3a');
    c.fillStyle='#141414';c.fillRect(vira?x+1:x+2,y,1,1);
  }
  function flor(c,t){
    const {W,H}=S;const P=pal();const fx=Math.round(W*.38),fy=Math.round(H*.9),hh=Math.round(H*.09);const sw=Math.sin(t*1.3)*1.4;
    for(let i=0;i<hh;i++){c.fillStyle=P.grass[0];c.fillRect(Math.round(fx+sw*(i/hh)),fy-i,1,1);}
    c.fillStyle=P.grass[0];c.fillRect(fx-2,fy-Math.round(hh*.4),2,1);c.fillRect(fx+1,fy-Math.round(hh*.55),2,1);
    const hx=Math.round(fx+sw),hy=fy-hh;c.fillStyle=P.flower[0];c.fillRect(hx-2,hy-1,5,3);c.fillRect(hx-1,hy-2,3,5);c.fillStyle=P.flower[1];c.fillRect(hx,hy,1,1);
  }
  function quadro(t){
    S.t=t;const {W,H,hor}=S;const c=ctx;c.clearRect(0,0,W,H);c.drawImage(bg,0,0);
    const mx=Math.round(S.mx*2);
    for(const n of nuvens){if(!reduz)n.x+=n.v*.016*(cfg.vel||1);if(n.x>W+10)n.x=-n.c.width-5;const cx=(n.x+n.c.width/2)/W;const meio=cfg.calma&&!S.port&&cx>.22&&cx<.78;if(meio)c.globalAlpha=.3;c.drawImage(n.c,Math.round(n.x+mx*n.z),n.y);c.globalAlpha=1;}
    if(cfg.borb&&!S.mar&&ESTACAO!=='inverno'&&!molhado())borboleta(c,t,W*(.5+Math.sin(t*.25)*.28),S.port&&cfg.calma?H*(.92+Math.sin(t*.8)*.02):hor*(.75+Math.sin(t*.8)*.18));
    if(S.mar)quadroMar(c,t);
    // tufos balançando
    for(const g of tufos){const s=Math.sin(t*1.7-g.x*.09+g.y*.03)>.45?1:0;c.fillStyle=g.c;c.fillRect(g.x,g.y-g.h+1,1,g.h-1);c.fillRect(g.x+s,g.y-g.h,1,1);}
    if(cfg.note)notebook(c,t);
    if(cfg.flor)flor(c,t);
    const frente=S.port&&cfg.calma;if(!frente)festaFundo(c,t);quadroBichos(c,t);if(frente)festaFundo(c,t);
    if(cfg.cobra&&!S.mar&&ESTACAO!=='inverno')cobra(c,t,Math.round(H*(cfg.cobraY||.84)));
    // copa com balanço
    const sa=Math.round(Math.sin(t*.9)*1),sb=Math.round(Math.sin(t*.9+1.2)*1);
    if(copaA){c.drawImage(copaA,sa-mx,0);if(cfg.passaro)passaro(c,t);c.drawImage(copaB,sb-mx,0);}
    cai(c,t);festaFrente(c,t);chuva(c,t);
    if(MODO==='noite'&&ESTACAO!=='inverno'&&!molhado())for(const f of vagalumes){const a=(Math.sin(t*2+f.f)+1)/2;if(a<.35)continue;const x=Math.round(f.x+Math.sin(t*.5+f.f)*6),y=Math.round(f.y+Math.cos(t*.4+f.f)*4);
      c.fillStyle=`rgba(227,194,122,${a*.25})`;c.fillRect(x-1,y-1,3,3);c.fillStyle=`rgba(255,236,170,${a})`;c.fillRect(x,y,1,1);}
    // bordas de pixel se desfazendo
    const eb=cfg.baixo?cfg.baixo+(S.port&&cfg.calma?0:S.prog*(cfg.baixoVel||1.1)):0,et=cfg.cima?cfg.cima+(cfg.cimaProg?S.prog2:0):0;
    if(eb>0)for(let y=H-1;y>=0;y--){const yn=y/H,th=(yn-(1-eb))/eb;if(th<=0)break;if(th>=1){c.clearRect(0,y,W,1);continue;}
      const tt=Math.pow(th,.85);for(let x=0;x<W;x++)if(hs[y*W+x]<tt)c.clearRect(x,y,1,1);}
    if(et>0)for(let y=0;y<H;y++){const yn=y/H,th=1-yn/et;if(th<=0)break;if(th>=1){c.clearRect(0,y,W,1);continue;}
      const tt=Math.pow(th,.85);for(let x=0;x<W;x++)if(hs[y*W+x]<tt)c.clearRect(x,y,1,1);}
  }
  return {S,tam,monta,quadro,anc};
}


/* ---------- borda que se desfaz entre duas seções ---------- */
function Borda(cv){
  const ctx=cv.getContext('2d');const S={W:0,H:0};let hs;
  const de=cv.dataset.de,para=cv.dataset.para,tipo=cv.dataset.tipo||'grama';
  function tam(){const r=cv.getBoundingClientRect();const px=r.width>900?4:3;S.W=Math.max(40,Math.round(r.width/px));S.H=Math.max(8,Math.round(r.height/px));cv.width=S.W;cv.height=S.H;
    hs=new Float32Array(S.W*S.H);for(let y=0;y<S.H;y++)for(let x=0;x<S.W;x++)hs[y*S.W+x]=.55*hash(Math.floor(x/2)*1.3,Math.floor(y/2)*2.1)+.45*hash(x*1.7,y*2.3);}
  function quadro(t){const {W,H}=S;const c=ctx;c.fillStyle=de;c.fillRect(0,0,W,H);
    // a seção de baixo sobe em pixels
    for(let y=0;y<H;y++){const th=Math.pow(y/H,1.1);for(let x=0;x<W;x++){
      let h=hs[y*W+x];if(tipo==='grama'){const crista=vn(x/3,1)*.35+vn(x/11,7)*.25;h=h*.6+(1-crista)*.4;}
      if(h<th){c.fillStyle=para;c.fillRect(x,y,1,1);}}}
    if(tipo==='grama'){const P=pal();
      for(let x=0;x<W;x+=2){const base=Math.round(H*(.45+.35*vn(x/9,3)));const hh=2+Math.round(hash(x,5)*4);const s=Math.sin(t*1.6-x*.08)>.4?1:0;
        c.fillStyle=P.grass[1+Math.floor(hash(x,6)*2)];c.fillRect(x,base-hh+1,1,hh);c.fillRect(x+s,base-hh,1,1);}
      for(let i=0;i<6;i++){const a=(Math.sin(t*2+i*1.7)+1)/2;if(a<.5)continue;const x=Math.round((hash(i,9)*W+t*3*(i%2?1:-1)+W*4)%W),y=Math.round(H*(.2+hash(i,8)*.5)+Math.sin(t+i)*2);
        c.fillStyle=`rgba(227,194,122,${a*.3})`;c.fillRect(x-1,y-1,3,3);c.fillStyle=`rgba(255,236,170,${a})`;c.fillRect(x,y,1,1);}}
  }
  return {S,tam,monta:tam,quadro,cv};
}

/* ---------- montagem na página ---------- */
const cvCapa=document.querySelector('.cena-capa');
const capa=Cena(cvCapa,{calma:true,bichos:4,arvore:'esq',note:true,lapX:.785,lapY:.74,lapW:.11,lapXc:.6,lapYc:.9,borb:true,cobra:true,passaro:true,flor:false,baixo:.06,baixoVel:.35,arvorePeq:true});capa.cv=cvCapa;
const cenas=[capa];
document.querySelectorAll('.faixa-px canvas').forEach(cv=>{const c=Cena(cv,{bichos:4,desloc:4,arvore:'dir',hor:.72,borb:true,passaro:true,cobra:true,cobraY:.88,trilha:false,cima:.12,cimaProg:true,baixo:.12,baixoVel:0,nuvens:4});c.cv=cv;cenas.push(c);});
document.querySelectorAll('canvas.borda-px').forEach(cv=>{cenas.push(Borda(cv));});
const gr=document.querySelector('.grama-fim canvas');if(gr){const g=Cena(gr,{hor:0,trilha:false,cima:.35,cobra:true,cobraY:.72,nuvens:0,arvorePeq:false});g.cv=gr;cenas.push(g);}

/* cartões de evento sobre o notebook */
const box=document.querySelector('.ev-pilha');
const EV=[['Lição concluída','Lesson done','Olá, mundo · Coral.py'],['Mundo liberado','World unlocked','Seletores · Silk.web'],['Conquista','Badge','7 dias seguidos'],['Missão concluída','Mission done','Ownership · Hermit.rs'],['Certificado','Certificate','Mundo 1 · Sepia.lab'],['Lição concluída','Lesson done','Médias · Finch.stat'],['Desafio','Challenge','Busca binária · Octopus.alg']];
let ei=0;const en=()=>document.documentElement.lang==='en';
function evento(){const [pt,ing,txt]=EV[ei++%EV.length];const d=document.createElement('div');d.className='ev rodando';
  d.innerHTML='<span class="pt"></span><small></small> ';d.querySelector('small').textContent=en()?'Running':'Em andamento';d.append(txt);box.appendChild(d);
  setTimeout(()=>{d.classList.remove('rodando');d.querySelector('small').textContent=en()?ing:pt;},1300);
  const vs=[...box.children].filter(x=>!x.classList.contains('sai'));if(vs.length>(innerWidth<700?2:3)){const v=vs[0];v.classList.add('sai');setTimeout(()=>v.remove(),500);}}
function posPilha(){const L=capa.anc.lap;if(!box)return;box.style.display=L?'':'none';if(!L)return;const px=capa.S.px,sh=Math.round(L.w*.62);
  box.style.left=Math.max(12,Math.min((L.x+L.w*.5)*px-box.offsetWidth*.5,innerWidth-box.offsetWidth-12))+'px';box.style.bottom=(cvCapa.clientHeight-(L.y-sh)*px+12)+'px';}
if(box){evento();setTimeout(evento,500);setTimeout(evento,1000);if(!reduz)setInterval(evento,2600);}

function tamTudo(){cenas.forEach(c=>c.tam());posPilha();}

/* laço */
const vis=new Set();
const io=new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting?vis.add(e.target):vis.delete(e.target)),{rootMargin:'120px'});
cenas.forEach(c=>io.observe(c.cv));
let ult=0;
function laco(ms){requestAnimationFrame(laco);if(ms-ult<33)return;ult=ms;const t=ms/1000,vh=innerHeight;
  capa.S.prog=cl(scrollY/(cvCapa.clientHeight*.95),0,1);
  for(const c of cenas){if(c.S.prog2!==undefined||c.cv.closest('.faixa-px')){const r=c.cv.getBoundingClientRect();c.S.prog2=cl((r.top-vh*.15)/(vh*.6),0,1)*.85;}
    if(vis.has(c.cv))c.quadro(t);}}
addEventListener('pointermove',e=>{capa.S.mx=(e.clientX/innerWidth-.5);});

/* escolha do cenário: o lugar fica guardado no navegador; a estação vale até fechar a aba,
   para a próxima visita começar de novo na estação de São Paulo */
const linhaSP=document.querySelector('#agora-sp');
const FASES={noite:['noite','night'],aurora:['sol nascendo','sunrise'],dia:['dia','day'],poente:['pôr do sol','sunset']};
const NOMES={limpo:['céu aberto','clear sky'],nublado:['nublado','cloudy'],garoa:['chuva leve','light rain'],chuva:['chuva','rain'],tempestade:['tempestade','thunderstorm']};
const NOMEFESTA={natal:['Feliz Natal!','Merry Christmas!'],anonovo:['Feliz Ano‑Novo!','Happy New Year!'],carnaval:['é Carnaval!',"it's Carnival!"],junina:['festa junina','June festival'],aniversario:['hoje tem aniversário!',"it's a birthday!"]};
function nomeFesta(i){if(FESTA!=='fauna')return NOMEFESTA[FESTA][i];const n=anosFauna();return i?'Code Fauna turns '+n+'!':'a Code Fauna faz '+n+(n>1?' anos!':' ano!');}
let temTempo=TESTE.has('tempo');
function conta(){if(!linhaSP)return;const d=agoraSP(),h=String(d.getUTCHours()).padStart(2,'0')+':'+String(d.getUTCMinutes()).padStart(2,'0');
  ['pt','en'].forEach((l,i)=>{linhaSP.dataset[l]=(i?'São Paulo now: ':'São Paulo agora: ')+h+' · '+FASES[FASE][i]+(temTempo?' · '+NOMES[TEMPO][i]:'')+(FESTA?' · '+nomeFesta(i):'');});linhaSP.textContent=linhaSP.dataset[en()?'en':'pt'];}
function marca(){const b=document.body;b.classList.toggle('dia',MODO==='dia');b.classList.toggle('oceano',LUGAR==='oceano');b.dataset.estacao=ESTACAO;b.dataset.tempo=TEMPO;b.dataset.fase=FASE;b.dataset.festa=FESTA;
  const atual={lugar:LUGAR,estacao:ESTACAO};
  for(const k in atual)document.querySelectorAll('button[data-'+k+']').forEach(x=>x.setAttribute('aria-pressed',String(x.dataset[k]===atual[k])));conta();}
function refaz(){marca();cenas.forEach(c=>c.monta());posPilha();if(reduz)cenas.forEach(c=>c.quadro(4));}
function escolhe(k,v){if(k==='lugar'){LUGAR=v;try{localStorage.setItem('code-fauna-cenario',JSON.stringify({lugar:LUGAR}));}catch(e){}}else{ESTACAO=v;naSessao('code-fauna-estacao',v);}refaz();}
for(const k of ['lugar','estacao'])document.querySelectorAll('button[data-'+k+']').forEach(b=>b.addEventListener('click',()=>escolhe(k,b.dataset[k])));

/* tempo em São Paulo agora (Open-Meteo, sem chave). Sem resposta, o céu fica aberto. */
function lerTempo(c){const w=c.weather_code;if(w>=95)return 'tempestade';if([63,65,66,67,73,75,81,82,86].includes(w))return 'chuva';if(w>=51)return 'garoa';return w>=3||c.cloud_cover>80?'nublado':'limpo';}
function usaTempo(t){temTempo=true;if(t===TEMPO){conta();return;}TEMPO=t;refaz();}
async function buscaTempo(){
  if(TESTE.has('tempo'))return;
  try{const g=JSON.parse(naSessao('code-fauna-tempo')||'null');if(g&&Date.now()-g.em<6e5&&TEMPOS.includes(g.t)){usaTempo(g.t);return;}}catch(e){}
  const para=new AbortController(),lim=setTimeout(()=>para.abort(),8000);
  try{const r=await fetch('https://api.open-meteo.com/v1/forecast?latitude=-23.55&longitude=-46.63&current=weather_code,cloud_cover',{signal:para.signal,credentials:'omit',referrerPolicy:'no-referrer'});
    if(!r.ok)return;const t=lerTempo((await r.json()).current);naSessao('code-fauna-tempo',JSON.stringify({t,em:Date.now()}));usaTempo(t);}catch(e){}finally{clearTimeout(lim);}}
/* a cada minuto confere o sol; a cada 15, o tempo */
let voltas=0;setInterval(()=>{if(document.hidden)return;const f=faseSP(),fe=festaSP();if(f!==FASE||fe!==FESTA){FASE=f;FESTA=fe;MODO=f==='noite'?'noite':'dia';refaz();}else conta();if(++voltas%15===0)buscaTempo();},6e4);
marca();

/* aparecer ao rolar, em cascata */
const alvos='.manifesto .lede p, .manifesto .mvv li, .manifesto .engine li, .manifesto .sub-h, .manifesto .display, .tracks-sec .display, .tracks-sec .note, .games .display, .games .note, .abas, .grupo-h, .grupo li, .open .display, .open .wrap > *:not(.display):not(.eyebrow), .promises li, .foot-claim';
const els=[...document.querySelectorAll(alvos)];
const ior=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');ior.unobserve(e.target);}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
els.forEach((el,i)=>{el.classList.add('rv');const irm=[...el.parentElement.children].indexOf(el);el.style.setProperty('--d',Math.min(irm,8)*70+'ms');ior.observe(el);});

tamTudo();let rt;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(tamTudo,150);});
if(document.fonts)document.fonts.ready.then(posPilha);
if(reduz)cenas.forEach(c=>c.quadro(4));else requestAnimationFrame(laco);
buscaTempo();
})();
