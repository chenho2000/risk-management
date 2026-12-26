"""Figures for 21.15, 24.9 and 27.7. Run with advanced.py in the same directory."""
from pathlib import Path
from html import escape
from contextlib import redirect_stdout
from io import StringIO
from advanced import liquidity, mdp, cascade
import numpy as np

ink,teal,muted,copper,line='#173848','#07745f','#506a77','#a14717','#dae6e4'

def text(x,y,s,size=17,anchor='middle',color=ink,weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{weight}">{escape(str(s))}</text>'

def rect(x,y,w,h,c):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}"/>'

def save(q,title,subtitle,body,height=365):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 950 {height}" width="950" height="{height}" font-family="Arial, PingFang SC, sans-serif"><title>{escape(title)}</title>'
    svg+=rect(0,0,950,height,'white')+text(24,33,title,22,'start',ink,650)+text(24,61,subtitle,17,'start',muted)
    Path(q+'.svg').write_text(svg+body+'</svg>',encoding='utf-8')

def schedule(q):
    body=''
    for val in (0,10,20,30,40):
        y=307-val*5.35
        body+=rect(72,y,842,1,line)+text(57,y+6,val,16,'end',muted)
    for i,v in enumerate(q):
        x=125+105*i
        body+=rect(x-28,307-5.35*v,56,5.35*v,teal if v>=25 else '#548099')
        body+=text(x,301-5.35*v if v>=25 else 330-5.35*v,f'{v:.3f}',16,'middle',ink if v>=25 else 'white',600)
        body+=text(x,335,'D'+str(i+1),17,'middle',muted)
    body+='<path d="M72 173.25 H914" stroke="#b35b22" stroke-dasharray="6 4" stroke-width="2.5"/>'
    save('21.15','99% 置信度下的每日卖出量　/　Daily sales at 99% confidence',
         '千单位 / Thousands of units　·　虚线为每日均卖 25 千单位 / Dashed line at 25 thousand per day',body)

def table(q,title,subtitle,columns,rows,foot):
    body=rect(23,88,905,41,ink)
    ncol=len(columns)
    loc=[100]+[180+(k+.5)*738/(ncol-1) for k in range(ncol-1)]
    body+=''.join(text(x,115,v,18,'middle','white',600)for x,v in zip(loc,columns))
    for i,row in enumerate(rows):
        y=131+50*i
        body+=rect(23,y,905,48,'#e8f4ef' if i==len(rows)-1 else '#f2f6f7')
        body+=''.join(text(x,y+31,v,19,'middle',teal if i==len(rows)-1 else ink,600 if i==len(rows)-1 else 400)for x,v in zip(loc,row))
    y=131+50*len(rows)
    save(q,title,subtitle,body+text(25,y+27,foot,17,'start',muted),y+45)

if __name__=='__main__':
    with redirect_stdout(StringIO()):
        q=liquidity(200,8,.2,.15,.1,1.5,.99)
        h=mdp()
        tail=cascade()
    units=np.rint(q*1000).astype(int)
    units[5]+=200000-units.sum()
    schedule(units/1000)
    table('24.9','四年平均利率分布　/　Distribution of four-year average coupons',
          '初始四年，每档波动率 500 条路径　/　First four contract years, 500 paths per volatility',
          ['季度 SD','1.76%','(1.76,2]%','(2,3]%','(3,5]%','(5,10]%','>10%'],
          [[str(bp)+' bp',*hist] for bp,hist in h.items()],
          '格内为模拟次数。各行合计 500。　Cells count trials. Each row sums to 500.')
    rows=[[str(i+1) if i<6 else '7 × 0.25',*[f'{x:,.2f}' for x in w]]for i,w in enumerate(tail[:7]/1000)]
    es=(tail[:6].sum(axis=0)+.25*tail[6])/6250
    rows.append(['ES',*[f'{x:,.2f}' for x in es]])
    table('27.7','级联计算的尾部损失　/　Tail losses in the cascade calculation',
          '单位为千美元，每列单独降序　/　USD thousands, ranked separately within each column',
          ['排名 / Rank','全部 / All','CAC + Nikkei','仅 CAC / CAC only'],rows,
          '第七行列出原损失，求均值时只计 25%。　Rank 7 shows the full amount. Its weight is one quarter.')
