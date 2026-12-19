/* Code Fauna · cenário em pixel art desenhado por código: capa animada, bordas que se desfazem,
   faixa de floresta, grama do rodapé, cartões de evento, botão dia/noite e entrada em cascata.
   Respeita "reduzir movimento": desenha uma vez e não anima. */
(()=>{
const reduz=matchMedia('(prefers-reduced-motion: reduce)').matches;
let MODO='noite';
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
    const {W,H}=S,P=PAL[cfg.modo||MODO],hor=Math.round(H*(cfg.hor??.62));
    // no celular, a área do texto fica calma: sem estrelas, nuvens, vagalumes nem árvore atrás das letras
    const port=W<H*1.1;S.port=port;const calma=(x,y)=>cfg.calma&&port&&x>W*.04&&x<W*.96&&y>H*.15&&y<H*.88;S.calma=calma;anc.galho=null;
    S.hor=hor;
    bg=off(W,H);const b=bg.getContext('2d');
    // céu
    for(let y=0;y<Math.min(hor+2,H);y++)for(let x=0;x<W;x++){
      const t=y/Math.max(1,hor);const i=cl(Math.floor(t*P.sky.length+bay(x,y)*.7),0,P.sky.length-1);
      b.fillStyle=P.sky[i];b.fillRect(x,y,1,1);
      if(P.star&&t<.7&&hash(x,y)>.993&&!calma(x,y)){b.fillStyle=P.star;b.fillRect(x,y,1,1);}
    }
    if(P.star&&cfg.lua!==false){const lx=Math.round(W*(port&&cfg.calma?.86:cfg.arvore==='esq'?.8:.62)),ly=Math.round(port&&cfg.calma?H*.09:hor*.25),lr=Math.max(3,Math.round(W*.018));
      for(let y=-lr;y<=lr;y++)for(let x=-lr;x<=lr;x++){if(x*x+y*y<=lr*lr){b.fillStyle=(x-lr*.3)**2+(y+lr*.2)**2<(lr*.45)**2?'#d9cfb4':'#f3ead2';b.fillRect(lx+x,ly+y,1,1);}}}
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
      for(let i=0;i<40;i++){const x=Math.round(tx+(hash(i,1)-.5)*W*.35),y=Math.round(base-2+hash(i,2)*H*.08);if(y<H){b.fillStyle=hash(i,3)>.5?'#e04b4b':'#f6f1e4';if(MODO==='noite'&&!cfg.modo)b.fillStyle=hash(i,3)>.5?'#6b2a2a':'#8c887a';b.fillRect(x,y,1,1);}}
      // copa
      const cx=tx+tw*.5,R=Math.max(10,W<H?W*.17:Math.min(W*(dir?.09:.11),H*.2));const ca=[],cb=[],sg=dir?1:-1;
      for(let i=0;i<11;i++){const a=hash(i,11)*Math.PI*2,d=hash(i,12)*R*1.5;ca.push({x:cx+Math.cos(a)*d*1.3+sg*R*.3,y:R*.3+Math.sin(a)*d*.55,r:R*(.55+hash(i,13)*.45)});}
      for(let i=0;i<8;i++){const a=hash(i,21)*Math.PI*2,d=hash(i,22)*R*1.2;cb.push({x:cx+Math.cos(a)*d*1.3-sg*R*.1,y:R*1.05+Math.sin(a)*d*.5,r:R*(.45+hash(i,23)*.4)});}
      if(!dir){ca.push({x:cx+R*1.6,y:R*.2,r:R*.9},{x:cx+R*.6,y:-R*.2,r:R});cb.push({x:cx-R*1.1,y:R*1.2,r:R*.7},{x:cx+R*1.3,y:R*1.1,r:R*.75});}
      const Pd={...P.leaf};blobs(copaA.getContext('2d'),W,H,ca,P.leaf.slice(0,4));blobs(copaB.getContext('2d'),W,H,cb,P.leaf);
    }
    // nuvens
    nuvens=[];const nn=cfg.nuvens??(MODO==='noite'?3:5);
    for(let i=0;i<nn;i++){const w=Math.round(W*(.14+hash(i,31)*.14)),h=Math.round(w*.45),c=off(w+2,h+2);const cs=[];
      for(let k=0;k<6;k++)cs.push({x:w*(.15+k*.14)+(hash(i,k)-.5)*w*.1,y:h*(.62-Math.sin(k/5*Math.PI)*.32),r:h*(.28+Math.sin(k/5*Math.PI)*.22)});
      blobs(c.getContext('2d'),w+2,h+2,cs,P.cloud,{cloud:1,jag:.08});
      nuvens.push({c,x:hash(i,32)*W*1.2-W*.1,y:Math.round(port&&cfg.calma?H*(.02+hash(i,33)*.08):hor*(.06+hash(i,33)*.45)),v:.6+hash(i,34)*1.2,z:.5+hash(i,35)});}
    // tufos de grama
    tufos=[];const nt=Math.round(W*(H-hor)/18);
    for(let i=0;i<nt;i++){const y=Math.round(hor+3+hash(i,41)*(H-hor-3));const t=(y-hor)/(H-hor);tufos.push({x:Math.round(hash(i,42)*W),y,h:1+Math.round(t*3+hash(i,43)),c:P.grass[t<.5?4:3]});}
    vagalumes=[];for(let i=0;i<26;i++){const v={x:hash(i,51)*W,y:hor*.5+hash(i,52)*(H-hor*.5),f:hash(i,53)*6};if(!calma(v.x,v.y))vagalumes.push(v);}
    // erosão
    hs=new Float32Array(W*H);for(let y=0;y<H;y++)for(let x=0;x<W;x++)hs[y*W+x]=.55*hash(Math.floor(x/2)*1.3,Math.floor(y/2)*2.1)+.45*hash(x*1.7,y*2.3);
    // âncora do notebook
    anc.lap=null;if(cfg.note&&!(port&&cfg.calma)){anc.lap={x:Math.round(W*(port?(cfg.lapXc??.36):(cfg.lapX??.52))),y:Math.round(H*(port?(cfg.lapYc??.8):(cfg.lapY??.73))),w:Math.max(26,Math.round(W*(port?.3:(cfg.lapW??.14))))};}
  }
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
    const {W,H}=S;const P=PAL[cfg.modo||MODO];const fx=Math.round(W*.38),fy=Math.round(H*.9),hh=Math.round(H*.09);const sw=Math.sin(t*1.3)*1.4;
    for(let i=0;i<hh;i++){c.fillStyle=P.grass[0];c.fillRect(Math.round(fx+sw*(i/hh)),fy-i,1,1);}
    c.fillStyle=P.grass[0];c.fillRect(fx-2,fy-Math.round(hh*.4),2,1);c.fillRect(fx+1,fy-Math.round(hh*.55),2,1);
    const hx=Math.round(fx+sw),hy=fy-hh;c.fillStyle=P.flower[0];c.fillRect(hx-2,hy-1,5,3);c.fillRect(hx-1,hy-2,3,5);c.fillStyle=P.flower[1];c.fillRect(hx,hy,1,1);
  }
  function quadro(t){
    S.t=t;const {W,H,hor}=S;const c=ctx;c.clearRect(0,0,W,H);c.drawImage(bg,0,0);
    const mx=Math.round(S.mx*2);
    for(const n of nuvens){if(!reduz)n.x+=n.v*.016*(cfg.vel||1);if(n.x>W+10)n.x=-n.c.width-5;const cx=(n.x+n.c.width/2)/W;const meio=cfg.calma&&!S.port&&cx>.22&&cx<.78;if(meio)c.globalAlpha=.3;c.drawImage(n.c,Math.round(n.x+mx*n.z),n.y);c.globalAlpha=1;}
    if(cfg.borb)borboleta(c,t,W*(.5+Math.sin(t*.25)*.28),S.port&&cfg.calma?H*(.92+Math.sin(t*.8)*.02):hor*(.75+Math.sin(t*.8)*.18));
    // tufos balançando
    for(const g of tufos){const s=Math.sin(t*1.7-g.x*.09+g.y*.03)>.45?1:0;c.fillStyle=g.c;c.fillRect(g.x,g.y-g.h+1,1,g.h-1);c.fillRect(g.x+s,g.y-g.h,1,1);}
    if(cfg.note)notebook(c,t);
    if(cfg.flor)flor(c,t);
    if(cfg.cobra)cobra(c,t,Math.round(H*(cfg.cobraY||.84)));
    // copa com balanço
    const sa=Math.round(Math.sin(t*.9)*1),sb=Math.round(Math.sin(t*.9+1.2)*1);
    c.drawImage(copaA,sa-mx,0);if(cfg.passaro)passaro(c,t);c.drawImage(copaB,sb-mx,0);
    if((cfg.modo||MODO)==='noite')for(const f of vagalumes){const a=(Math.sin(t*2+f.f)+1)/2;if(a<.35)continue;const x=Math.round(f.x+Math.sin(t*.5+f.f)*6),y=Math.round(f.y+Math.cos(t*.4+f.f)*4);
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
    if(tipo==='grama'){const P=PAL[MODO];
      for(let x=0;x<W;x+=2){const base=Math.round(H*(.45+.35*vn(x/9,3)));const hh=2+Math.round(hash(x,5)*4);const s=Math.sin(t*1.6-x*.08)>.4?1:0;
        c.fillStyle=P.grass[1+Math.floor(hash(x,6)*2)];c.fillRect(x,base-hh+1,1,hh);c.fillRect(x+s,base-hh,1,1);}
      for(let i=0;i<6;i++){const a=(Math.sin(t*2+i*1.7)+1)/2;if(a<.5)continue;const x=Math.round((hash(i,9)*W+t*3*(i%2?1:-1)+W*4)%W),y=Math.round(H*(.2+hash(i,8)*.5)+Math.sin(t+i)*2);
        c.fillStyle=`rgba(227,194,122,${a*.3})`;c.fillRect(x-1,y-1,3,3);c.fillStyle=`rgba(255,236,170,${a})`;c.fillRect(x,y,1,1);}}
  }
  return {S,tam,monta:tam,quadro,cv};
}

/* ---------- montagem na página ---------- */
const cvCapa=document.querySelector('.cena-capa');
const capa=Cena(cvCapa,{calma:true,arvore:'esq',note:true,lapX:.74,lapY:.74,lapW:.11,lapXc:.6,lapYc:.9,borb:true,cobra:true,passaro:true,flor:false,baixo:.06,baixoVel:.35,arvorePeq:true});capa.cv=cvCapa;
const cenas=[capa];
document.querySelectorAll('.faixa-px canvas').forEach(cv=>{const c=Cena(cv,{arvore:'dir',hor:.72,borb:true,passaro:true,cobra:true,cobraY:.88,trilha:false,cima:.12,cimaProg:true,baixo:.12,baixoVel:0,nuvens:4});c.cv=cv;cenas.push(c);});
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
function posPilha(){const L=capa.anc.lap;if(!L||!box)return;const px=capa.S.px,sh=Math.round(L.w*.62);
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

/* dia e noite */
function modo(m){MODO=m;document.body.classList.toggle('dia',m==='dia');document.querySelectorAll('[data-modo]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.modo===m)));
  cenas.forEach(c=>c.monta());posPilha();if(reduz)cenas.forEach(c=>c.quadro(4));}
document.querySelectorAll('[data-modo]').forEach(b=>b.addEventListener('click',()=>modo(b.dataset.modo)));

/* aparecer ao rolar, em cascata */
const alvos='.manifesto .lede p, .manifesto .mvv li, .manifesto .engine li, .manifesto .sub-h, .manifesto .display, .tracks-sec .display, .tracks-sec .note, .games .display, .games .note, .abas, .grupo-h, .grupo li, .open .display, .open .wrap > *:not(.display):not(.eyebrow), .promises li, .foot-claim';
const els=[...document.querySelectorAll(alvos)];
const ior=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');ior.unobserve(e.target);}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
els.forEach((el,i)=>{el.classList.add('rv');const irm=[...el.parentElement.children].indexOf(el);el.style.setProperty('--d',Math.min(irm,8)*70+'ms');ior.observe(el);});

tamTudo();let rt;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(tamTudo,150);});
if(document.fonts)document.fonts.ready.then(posPilha);
if(reduz)cenas.forEach(c=>c.quadro(4));else requestAnimationFrame(laco);
})();
