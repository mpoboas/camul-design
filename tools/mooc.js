const KEY='camul-progress';
let S={};
try{S=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){S={}}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}};
const mod=id=>(S[id]=S[id]||{units:[],answers:{},quiz:false});

function render(){
  let done=0;
  Object.keys(UNITS).forEach(id=>{
    const m=mod(id), n=UNITS[id]+1, d=m.units.length+(m.quiz?1:0); done+=d;
    const p=Math.round(d/n*100);
    document.querySelectorAll(`[data-pct="${id}"]`).forEach(e=>e.textContent=p+'%');
    document.querySelectorAll(`[data-bar="${id}"]`).forEach(e=>e.style.width=p+'%');
    const st=document.querySelector(`[data-st="${id}"]`);
    if(st){const base=st.textContent.split('·')[0].trim();st.textContent=base+' · '+(p===100?'concluído':p>0?p+'%':'por começar');}
    const link=document.querySelector(`.modlink[data-mod="${id}"]`); if(link) link.classList.toggle('done',p===100);
    const b=document.querySelector(`[data-qbadge="${id}"]`);
    if(b){const ok=Object.values(m.answers).filter(v=>v.first).length;b.textContent=m.quiz?`feito · ${ok}/${ANS[id].length} à primeira`:'por fazer';}
  });
  const p=Math.round(done/TOTAL*100);
  document.getElementById('coursepct').textContent=p+'%';
  document.getElementById('coursebar').style.width=p+'%';
}

document.querySelectorAll('[data-unit]').forEach(cb=>{
  const [id,i]=cb.dataset.unit.split(':'); cb.checked=mod(id).units.includes(+i);
  cb.addEventListener('change',()=>{const m=mod(id);m.units=m.units.filter(x=>x!==+i);if(cb.checked)m.units.push(+i);save();render();});
});

function showAnswer(qz,id,qi,v,announce){
  const box=qz.querySelectorAll('.q')[qi], a=ANS[id][qi], ok=v===a.c;
  box.querySelectorAll('.opt').forEach((o,k)=>{o.classList.toggle('right',ok&&k===v);o.classList.toggle('wrong',!ok&&k===v);o.querySelector('input').checked=k===v;});
  const fb=box.querySelector('.fb'); fb.hidden=false; fb.className='fb '+(ok?'right':'wrong');
  fb.innerHTML=`<b>${ok?'Certo.':'Ainda não.'}</b> ${a.f[v]}`+(ok?'':' Experimente outra opção.');
}
function score(qz,id){
  const m=mod(id), n=ANS[id].length, vals=Object.values(m.answers), done=vals.filter(x=>x.ok).length, first=vals.filter(x=>x.first).length;
  const s=qz.querySelector('.score');
  if(done===n){m.quiz=true;s.hidden=false;s.textContent=`Quiz concluído: ${first} de ${n} certas à primeira tentativa. ${first===n?'Excelente!':'Releia o feedback das que falhou.'}`;}
  else s.hidden=true;
}
document.querySelectorAll('[data-quiz]').forEach(qz=>{
  const id=qz.dataset.quiz;
  qz.querySelectorAll('.q').forEach((box,qi)=>{
    box.querySelectorAll('input').forEach(inp=>inp.addEventListener('change',()=>{
      const v=+inp.value, prevA=mod(id).answers[qi]; mod(id).answers[qi]={v,ok:v===ANS[id][qi].c,first:prevA?prevA.first:v===ANS[id][qi].c};
      showAnswer(qz,id,qi,v); score(qz,id); save(); render();
    }));
    const prev=mod(id).answers[qi]; if(prev) showAnswer(qz,id,qi,prev.v);
  });
  score(qz,id);
  qz.querySelector('[data-reset]').addEventListener('click',()=>{
    const m=mod(id); m.answers={}; m.quiz=false; save();
    qz.querySelectorAll('.opt').forEach(o=>{o.classList.remove('right','wrong');o.querySelector('input').checked=false;});
    qz.querySelectorAll('.fb').forEach(f=>f.hidden=true); qz.querySelector('.score').hidden=true; render();
    qz.querySelector('input').focus();
  });
});

document.getElementById('resetall').addEventListener('click',()=>{
  if(!window.confirm('Apagar todo o progresso guardado neste browser?')) return;
  S={}; save(); location.reload();
});

/* formulários: envio sem sair da página (Netlify Forms) */
document.querySelectorAll('form.discuss').forEach(f=>f.addEventListener('submit',async e=>{
  e.preventDefault();
  const msg=f.querySelector('.formmsg'), btn=f.querySelector('button[type=submit]');
  if(!f.checkValidity()){f.reportValidity();return;}
  btn.disabled=true; msg.textContent='A enviar...';
  try{
    const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()});
    if(!r.ok) throw new Error(r.status);
    f.reset(); msg.textContent='Mensagem enviada. Obrigado!';
  }catch(err){msg.textContent='Não foi possível enviar agora. Verifique a ligação e tente outra vez.';}
  btn.disabled=false;
}));
render();
