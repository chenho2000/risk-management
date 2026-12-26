const $=id=>document.getElementById(id),rows=[...document.querySelectorAll(".r")],headings=[...document.querySelectorAll("h2")],q=$("term"),f=$("filter"),c=$("chap");
let texts=rows.map(r=>r.textContent.toLowerCase().normalize('NFKC'));
function update(){
 let term=q.value.trim().toLowerCase().normalize("NFKC"),exact=/^q?\d+\.\d+$/.test(term),visible=new Set(),total=0,num=0;
 rows.forEach((r,i)=>{
  let show=(!c.value||c.value===r.dataset.c)&&(f.value==="all"||r.classList.contains(f.value))&&(!term||(exact?r.dataset.n===term.replace(/^q/,''):texts[i].includes(term)));
  r.hidden=!show;
  if(show){visible.add(r.dataset.c);total++;num+=r.classList.contains("chg")?1:0}
 });
 headings.forEach(h=>h.hidden=!visible.has(h.dataset.c));
 $("count").textContent=total+" 道题 / Exercises　·　"+num+" 道本次修订 / Revised";
 $("none").hidden=!!total;
}
q.oninput=update;c.onchange=f.onchange=()=>{update();window.scrollTo(0,0)};
$("reset").onclick=()=>{q.value=c.value='';f.value='all';update();window.scrollTo(0,0)};
if(location.hash==='#revised')f.value='chg';update();
