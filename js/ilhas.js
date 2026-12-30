/* Code Fauna · as ilhas da página inicial (decisão 0052).
   ferramentas/gerar_pagina.py escreve uma ilha por trilha, com um link por jogo. Aqui o chão de cada ilha é
   desenhado em pixels de 4 px, com as cores do continente dela no planeta (js/planeta.js), e o toque num bicho
   abre o cartaz do jogo na janela. Sem JavaScript, o bicho leva direto ao jogo. */
(()=>{
const ilhas=[...document.querySelectorAll('.ilha')];if(!ilhas.length)return;
const COR={'01':['#7d6bd1','#5a4ab0'],'02':['#6fbd6a','#4d9d5b'],'03':['#edb955','#d9983f'],'04':['#f5dca0','#e8c47f'],'05':['#2fa884','#1d8570'],'06':['#d9728c','#b35283'],'07':['#d9bfd0','#b99bbd'],'08':['#f09a3e','#d8742c'],'09':['#8fdc8a','#5fc27f'],'10':['#c3d98a','#93bf78']};
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),rnd=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const MAR=rgb('#0b1b2e'),RASO=[rgb('#17405f'),rgb('#2b86ab'),rgb('#6fd0d2')],AREIA=rgb('#f3dfae');
/* no computador, estas ilhas ficam duas a duas; as outras ocupam a largura toda */
const MEIA=new Set(['05','06','07','08','09','10']);
/* a 09 fica em duas fileiras para acompanhar a altura da vizinha, a 10 */
const colunas=(q,cel,n)=>cel?(q===4||q===2||innerWidth<375?2:3):innerWidth>1000&&MEIA.has(n)?(q===4||q===2||n==='09'?2:3):q>5?(q===6?(innerWidth>1000?6:3):4):q;
function chao(el){
 const cel=innerWidth<=700,cv=el.querySelector('canvas'),W=cv.width=Math.ceil(el.clientWidth/4),H=cv.height=Math.ceil(el.clientHeight/4),g=cv.getContext('2d'),im=g.createImageData(W,H),r=rnd(+el.dataset.n*97),[a,b]=COR[el.dataset.n].map(rgb);
 const topo=(el.querySelector('.ilha-c').offsetTop+(cel?46:66))/4,mx=cel?1.5:6,base=H-(el.querySelector('.ilha-breve')?20:11),raio=cel?16:26,f=+el.dataset.n*1.7,onda=(p,k)=>Math.sin(p*.19+f*k)*1.5+Math.sin(p*.071+f*2*k)*2.2+Math.sin(p*.43+k)*.8;
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){
  const E=mx+onda(y,1)*.55,D=W-mx+onda(y,2)*.55,T=topo+onda(x,3),B=base+onda(x,4)*.6,dx=Math.max(E+raio-x,x-(D-raio),0),dy=Math.max(T+raio-y,y-(B-raio),0),d=raio-Math.hypot(dx,dy),s=r();let c;/* d>0 = terra */
  if(d>1.6){const n=.5+.5*Math.sin(x*.11+f)*Math.sin(y*.16-f)+(s-.5)*.5,k=n>.72?0:n>.38?.5:1;c=a.map((v,i)=>v+(b[i]-v)*k);if(s>.985)c=c.map(v=>v*.86)}
  else if(d>0)c=AREIA;else if(d>-1.3-s)c=RASO[2];else if(d>-3-s*2)c=RASO[1];else if(d>-6-s*4)c=RASO[0];else c=s>.996?RASO[0]:MAR;
  const i=(y*W+x)*4;im.data[i]=c[0];im.data[i+1]=c[1];im.data[i+2]=c[2];im.data[i+3]=255}
 g.putImageData(im,0,0)}
ilhas.forEach(e=>{e.style.setProperty('--ci',`rgb(${rgb(COR[e.dataset.n][0]).map(v=>Math.round(v+(255-v)*.15))})`);e.classList.toggle('meia',MEIA.has(e.dataset.n))});
/* só redesenha a ilha que mudou de tamanho (janela, letras que chegam, idioma) */
const medida=new Map(),tudo=()=>{ilhas.forEach(e=>e.style.setProperty('--col',colunas(+e.dataset.q,innerWidth<=700,e.dataset.n)));
 ilhas.map(e=>[e,e.clientWidth+'x'+e.clientHeight]).forEach(([e,m])=>{if(medida.get(e)!==m){medida.set(e,m);chao(e)}})};
tudo();let t;const logo=()=>{clearTimeout(t);t=setTimeout(tudo,120)};
if('ResizeObserver'in window){const o=new ResizeObserver(logo);ilhas.forEach(e=>o.observe(e))}else addEventListener('resize',logo);

/* ---------- o cartaz do jogo ---------- */
const janela=document.getElementById('janela'),cabe=janela.querySelector('.cabe'),cartazes=document.getElementById('cartazes');
const abre=a=>{const p=cartazes.querySelector('#'+CSS.escape(a.dataset.jogo));if(!p||!janela.showModal)return false;
 const c=p.cloneNode(true);c.removeAttribute('id');c.querySelectorAll('[loading]').forEach(i=>i.removeAttribute('loading'));
 const as=document.createElement('p');as.className='assunto';as.textContent=a.querySelector('.placa b').textContent;c.querySelector('h3').after(as);
 cabe.replaceChildren(c);janela.setAttribute('aria-label',c.querySelector('h3').textContent);if(!janela.open)janela.showModal();janela.scrollTop=0;return true};
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('.ilha a[data-jogo]');if(!a||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;if(abre(a))e.preventDefault()});
janela.querySelector('.fecha').addEventListener('click',()=>janela.close());
janela.addEventListener('click',e=>{if(e.target===janela)janela.close()});

/* endereços antigos continuam valendo: #coral-py abre o cartaz, #grupo-04 vai à ilha e #jogos, #core e #studio, às ilhas */
const pelo=()=>{const id=decodeURIComponent(location.hash.slice(1)),m=/^grupo-(\d\d)$/.exec(id),a=id&&document.querySelector(`.ilha a[data-jogo="${CSS.escape(id)}"]`);
 const alvo=a?a.closest('.ilha'):m?document.getElementById('ilha-'+m[1]):['jogos','core','o-que-vem'].includes(id)?document.getElementById('mundos'):id==='studio'?document.getElementById('ilha-07'):null;
 if(!alvo)return;alvo.scrollIntoView({block:'start',behavior:'instant'});if(a)abre(a)};
addEventListener('hashchange',pelo);pelo();
})();
