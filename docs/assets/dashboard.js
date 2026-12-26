const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const KEY='rmfi-hull6-zh-24w-v1';
let data={};
try{data=JSON.parse(localStorage.getItem(KEY))||{}}catch{}
function count(){
 let n=0;
 $$('.week').forEach((w,i)=>{
   const ok=w.querySelector('input').checked;
   if(ok)n++;
   w.classList.toggle('done',ok);
   $('#jump option[value="'+w.id+'"]').textContent=(ok?'✓ ':'')+'第 '+(i+1)+' 周 · '+w.querySelector('h3').textContent;
 });
 $('progress').value=n;$('#status').textContent=n+' / 24 周';
}
function save(){
 try{localStorage.setItem(KEY,JSON.stringify(data))}catch{$('#status').textContent+=' · 仅本次有效'}
}
$$('.week').forEach((w,i)=>{
 const box=w.querySelector('input'),t=w.querySelector('textarea');
 box.checked=!!data[w.id]; t.value=data[w.id+'note']||'';
 box.addEventListener('change',()=>{data[w.id]=box.checked;count();save()});
 t.oninput=()=>{data[w.id+'note']=t.value;save()};
});
count();
$('#jump').onchange=e=>{if(e.target.value){location.hash=e.target.value;e.target.value=''}};
$('#next').onclick=()=>{location.hash=($$('.week').find(w=>!w.querySelector('input').checked)||$('#p17')).id};
$('#export').onclick=()=>{
 const s=$$('.week').map((w,i)=>'## '+(w.querySelector('input').checked?'[x] ':'[ ] ')+'第 '+(i+1)+' 周　'+w.querySelector('h3').textContent+'\n\n'+(w.querySelector('.actual').value?'实际用时 '+w.querySelector('.actual').value+' 分钟\n\n':'')+w.querySelector('textarea').value).join('\n\n');
 let url=URL.createObjectURL(new Blob(['# Hull 第六版 · 阅读记录\n\n'+s+'\n'],{type:'text/markdown;charset=utf-8'}));
 const a=document.createElement('a');a.href=url;a.download='RMFI-study-notes.md';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)
};
function calc(){
 const amt=+$('#cash').value, haircut=+$('#sale').value/100, val=10*(1-haircut), face=Math.min(10,Math.max(0,amt-5)/(1-haircut)),loss=face*haircut,gap=Math.max(0,amt-5-val);
 $('#cashlabel').textContent=amt.toFixed(1);$('#salelabel').textContent=(haircut*100).toFixed(0)+'%';
 $('#result').textContent='可用资金上限 '+(val+5).toFixed(2)+'　｜　售出账面价值 '+face.toFixed(2)+'　｜　已实现损失 '+loss.toFixed(2)+'　｜　缺口 '+gap.toFixed(2)+'　｜　卖出后权益 '+(5-loss).toFixed(2);
}
$('#cash').oninput=$('#sale').oninput=calc;calc();
window.addEventListener('beforeprint',()=>{$$('.quiz').forEach(d=>{d.dataset.show=String(d.open);d.open=true})});
window.addEventListener('afterprint',()=>{$$('.quiz').forEach(d=>{d.open=d.dataset.show==='true'})});

const level=$('#level');
function refresh(){
 const val=level.value;document.body.dataset.hrs=val;
 $$('.week').forEach(w=>{
  w.querySelector('.hours').textContent=val;
  const h=w.querySelector('.actual'),dif=Number(val)*60-Number(h.value);
  w.querySelector('.diff').textContent=h.value===''?'':(dif<0?'超出 '+(-dif)+' 分钟，优先补教材':'预算还剩 '+dif+' 分钟');
 });
}
level.value=['5','6','7'].includes(data.level)?data.level:'6';
level.onchange=()=>{let active=$$('.week').find(w=>w.getBoundingClientRect().top<=156&&w.getBoundingClientRect().bottom>=156);let prev=active?.getBoundingClientRect().top;data.level=level.value;refresh();save();if(active)window.scrollBy(0,active.getBoundingClientRect().top-prev)};
$$('.week').forEach(w=>{
 const a=w.querySelector('.actual');a.value=data[w.id+'min']||'';
 a.oninput=()=>{if(a.validity.valid){data[w.id+'min']=a.value;save();refresh()}}
});
refresh()
