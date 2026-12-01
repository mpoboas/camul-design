const arts=[...document.querySelectorAll('.art')], q=document.getElementById('q'), count=document.getElementById('count');
const params=new URLSearchParams(location.search);
let topic=['cor','comp','mooc'].includes(params.get('tema'))?params.get('tema'):'all', type='all';
function setPressed(attr,val){document.querySelectorAll(`.chip[data-${attr}]`).forEach(c=>c.setAttribute('aria-pressed',String(c.dataset[attr]===val)));}
function run(){
  const t=q.value.trim().toLowerCase(); let n=0;
  arts.forEach(a=>{const ok=(topic==='all'||a.dataset.topic===topic)&&(type==='all'||a.dataset.type===type)&&(!t||a.dataset.search.includes(t));a.hidden=!ok;if(ok)n++;});
  count.textContent=`${n} ${n===1?'trabalho':'trabalhos'}`;
  document.getElementById('empty').hidden=n>0;
}
document.querySelectorAll('.chip[data-topic]').forEach(c=>c.addEventListener('click',()=>{topic=c.dataset.topic;setPressed('topic',topic);run();}));
document.querySelectorAll('.chip[data-type]').forEach(c=>c.addEventListener('click',()=>{type=c.dataset.type;setPressed('type',type);run();}));
q.addEventListener('input',run);
setPressed('topic',topic); run();
