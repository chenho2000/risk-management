const chapters={"1": ["风险与回报的权衡", "Introduction: Risk–Return Trade-offs"], "2": ["银行", "Banks"], "3": ["保险公司与养老金计划", "Insurance Companies and Pension Plans"], "4": ["基金管理人", "Fund Managers"], "5": ["金融工具", "Financial Instruments"], "6": ["场外衍生品市场", "The OTC Derivatives Market"], "7": ["证券化与全球金融危机", "Securitization and the Global Financial Crisis"], "8": ["波动率", "Volatility"], "9": ["相关性与 Copula", "Correlations and Copulas"], "10": ["估值与情景分析", "Valuation and Scenario Analysis"], "11": ["风险价值与预期短缺", "Value at Risk and Expected Shortfall"], "12": ["历史模拟与极值理论", "Historical Simulation and Extreme Value Theory"], "13": ["模型构建法", "Model-Building Approach"], "14": ["利率风险", "Interest Rate Risk"], "15": ["衍生品风险", "Derivatives Risk"], "16": ["情景分析与压力测试", "Scenario Analysis and Stress Testing"], "17": ["估计违约概率", "Estimating Default Probabilities"], "18": ["估值调整", "xVAs"], "19": ["信用风险价值", "Credit Value at Risk"], "20": ["操作风险", "Operational Risk"], "21": ["流动性风险", "Liquidity Risk"], "22": ["模型风险管理", "Model Risk Management"], "23": ["气候风险、ESG 与可持续性", "Climate Risk, ESG, and Sustainability"], "24": ["全面风险管理", "Enterprise Risk Management"], "25": ["巴塞尔 I、II 与偿付能力 II", "Basel I, Basel II, and Solvency II"], "26": ["危机后的监管改革", "Basel II.5, Basel III, and Other Post-Crisis Changes"], "27": ["交易账簿根本性审查", "Fundamental Review of the Trading Book"], "28": ["经济资本与 RAROC", "Economic Capital and RAROC"], "29": ["金融创新", "Financial Innovation"]},scheduled=["1.4", "10.7", "11.1", "11.5", "11.9", "12.1", "12.5", "13.1", "13.6", "13.8", "14.1", "14.6", "14.7", "15.1", "15.3", "15.9", "16.1", "16.2", "16.5", "17.11", "17.5", "17.7", "18.1", "18.7", "18.9", "19.3", "19.6", "19.7", "2.3", "2.6", "20.10", "20.6", "21.11", "21.6", "21.7", "22.11", "22.3", "23.5", "23.8", "24.1", "24.4", "25.1", "25.15", "25.2", "26.2", "26.8", "26.9", "27.4", "27.5", "28.1", "28.8", "29.1", "29.5", "29.8", "3.14", "3.3", "4.13", "4.2", "5.15", "5.20", "5.3", "6.4", "6.7", "6.8", "7.12", "7.3", "7.8", "8.10", "8.4", "8.8", "9.10", "9.2"];
const $=id=>document.getElementById(id),cards=[...document.querySelectorAll('article')],sel=$('chapter'),bar=$('search'),type=$('type'),lang=$('lang');
const get=(k,d)=>{try{return JSON.parse(localStorage.getItem('hull6-worked-'+k))||d}catch{return d}};
const set=(k,v)=>{try{localStorage.setItem('hull6-worked-'+k,JSON.stringify(v));return true}catch{return false}};
const stars=new Set(get('star',[])),texts=new Map(),plan=new Set(scheduled);
let hiddenAll=false;
sel.add(new Option('全书 / All chapters','0'));
for(const [k,ab]of Object.entries(chapters))sel.add(new Option(String(k).padStart(2,'0')+'　'+ab.join(' / '),k));
const normalized=s=>s.normalize('NFKC').toLowerCase().trim();
function updateStar(a){
 const on=stars.has(a.dataset.n),b=a.querySelector('.star');
 b.textContent=on?'★':'☆'; b.setAttribute('aria-pressed',String(on));
}
for(const a of cards){
 updateStar(a);
 texts.set(a,normalized(a.querySelector('.titles').textContent+' '+a.querySelector('.cols').textContent));
}

function fold(a,y){

 a.querySelector('.answer').classList.toggle('folded',y);
 const b=a.querySelector('.reveal');
 b.textContent=y?'查看题解 / Show solution':'收起题解 / Hide';b.setAttribute('aria-expanded',String(!y));
}
function draw(){
 let hits=0,p=0,term=normalized(bar.value),words=term.split(/\s+/),ch=Number(sel.value),f=type.value,exact=/^(?:q)?\d{1,2}\.\d{1,2}$/.test(term);
 for(const a of cards){
  let d=a.dataset;
  let show=(!ch||+d.c===ch)&&(f==='all'||f===d.t||(f==='saved'&&stars.has(d.n))||(f==='check'&&d.check==='1')||(f==='plan'&&plan.has(d.n)));
  if(show&&term)show=exact?d.n===term.replace(/^q/,''):words.every(w=>texts.get(a).includes(w)||d.n.includes(w));
  a.hidden=!show;if(show){hits++;if(d.t==='p')p++}
 }
 $('where').textContent=ch?String(ch).padStart(2,'0')+'　'+chapters[ch].join(' / '):'全书 / All chapters';
 $('count').textContent=hits?hits+' 题 / questions　 ·　'+p+' Practice　 ·　'+(hits-p)+' Further':'没有匹配的题目 / No matching questions';
 $('prev').disabled=ch<=1;$('next').disabled=ch===0||ch===29;
}
function topOfList(){ $('heading').scrollIntoView({block:'start'}) }
function clearAnchor(){
 if(location.hash)history.replaceState(null,'',location.pathname+location.search);
}
function jump(){
 let s=location.hash.slice(1),a=$(s);
 if(s==='reader')return;
 if(a&&a.matches('article')){
  sel.value=a.dataset.c;bar.value='';type.value='all';fold(a,false);
  draw();requestAnimationFrame(()=>a.scrollIntoView({block:'start'}))
 }else{
  let c=Number(s.replace(/^chapter/,''));sel.value=String(chapters[c]?c:1);
  bar.value='';type.value='all';draw();if(c)topOfList()
 }
}
sel.onchange=()=>{clearAnchor();bar.value='';draw();topOfList()};
bar.oninput=()=>{clearAnchor();sel.value='0';draw();topOfList()};
type.onchange=()=>{clearAnchor();sel.value='0';bar.value='';draw();topOfList()};
lang.value=get('lang','both');
function language(){document.body.dataset.lang=lang.value;document.documentElement.lang=lang.value==='en'?'en':'zh-CN';set('lang',lang.value)}
lang.onchange=language;
$('cards').onclick=e=>{
 const a=e.target.closest('article');if(!a)return;
 if(e.target.matches('.star')){
  const k=a.dataset.n;if(stars.has(k))stars.delete(k);else stars.add(k);
  if(!set('star',[...stars]))$('count').textContent='收藏仅在本页有效 / Saved only for this session';
  updateStar(a);if(type.value==='saved')draw()
 }else if(e.target.matches('.reveal'))fold(a,e.target.getAttribute('aria-expanded')==='true');
};
function foldAll(y){
 hiddenAll=y;for(const a of cards)fold(a,y);
 $('collapse').textContent=y?'全部展开 / Show all':'全部收起 / Hide all';
}
$('collapse').onclick=()=>foldAll(!hiddenAll);
$('reset').onclick=()=>{clearAnchor();foldAll(false);jump();topOfList()};
$('next').onclick=()=>{location.hash='chapter'+(+sel.value+1)};
$('prev').onclick=()=>{location.hash='chapter'+(+sel.value-1)};
window.addEventListener('hashchange',jump);
language();jump();
