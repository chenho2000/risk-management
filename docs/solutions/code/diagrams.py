from pathlib import Path
from math import sqrt
from html import escape
from xml.etree.ElementTree import fromstring
ink='#153849'
muted='#526875'
green='#037869'
red='#b24b2a'
blue='#365fa3'
gold='#8c5516'
slate='#6d7c88'
def plot(q,ylabel,xlabel,xlim,ylim,xticks,yticks,series,marks=(),focus=None):
    left,top,right,bottom=81,57,684,270
    W,H=720,340
    a,b=xlim
    c,d=ylim
    def xx(x):return left+(right-left)*(x-a)/(b-a)
    def yy(y):return bottom-(bottom-top)*(y-c)/(d-c)
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{q} {escape(ylabel)} / {escape(xlabel)}"><title>{q} · {escape(ylabel)} / {escape(xlabel)}</title><rect width="{W}" height="{H}" fill="#ffffff" rx="14"/><g font-family="Arial, PingFang SC, Microsoft YaHei, sans-serif">']
    def label(x,y,t,anchor='middle',color=muted,size=14,heavy=400,outline=False):
        extra=' stroke="#ffffff" stroke-width="5" paint-order="stroke" stroke-linejoin="round"' if outline else ''
        out.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" fill="{color}" font-weight="{heavy}" font-size="{size}"{extra}>{escape(str(t))}</text>')
    def line(x1,y1,x2,y2,color='#dee7e8',width=1,dash=''):
        dash=f' stroke-dasharray="{dash}"' if dash else ''
        out.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{color}" stroke-width="{width}"{dash}/>')
    label(28,30,ylabel,'start',ink,16,600)
    label((right+left)/2,324,xlabel,'middle',ink,16,600)
    for xt in xticks:
        x=xx(xt)
        line(x,top,x,bottom)
        label(x,bottom+22,str(xt).replace('-','−'))
    for yt in yticks:
        y=yy(yt)
        line(left,y,right,y,'#9bafb7' if yt==0 else '#dee7e8',1.5 if yt==0 else 1)
        label(left-12,y+5,format(yt,',').replace('-','−'),'end')
    line(left,top,left,bottom,'#9fb2b7',1.2)
    line(left,bottom,right,bottom,'#9fb2b7',1.2)
    if focus is not None:
        for px,py in focus:
            x=xx(px);y=yy(py)
            line(x,y,x,bottom,'#718d92',1.2,'3 4')
    for i,(name,col,dash,coords) in enumerate(series):
        if name:
            lx,txt=name
            line(lx,25,lx+25,25,col,3.3,dash)
            label(lx+32,30,txt,'start',ink,14,500)
        dash=f' stroke-dasharray="{dash}"' if dash else ''
        points=' '.join(f'{xx(x):.2f},{yy(y):.2f}' for x,y in coords)
        out.append(f'<polyline fill="none" stroke="{col}" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round" points="{points}"{dash}/>')
    for x,y,txt,dx,dy,co in marks:
        px,py=xx(x),yy(y)
        out.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="4.9" stroke="#ffffff" stroke-width="1.7" fill="{co}"/>')
        if txt:label(px+dx,py+dy,txt,'start' if dx>0 else ('end' if dx<0 else 'middle'),co,14,600,True)
    out.append('</g></svg>')
    whole=''.join(out);fromstring(whole)
    Path(q+'.svg').write_text(whole)
def wset(n=160):
    return [i/n for i in range(n+1)]
def pts(fn,xx):return [(x,fn(x)) for x in xx]
def port(w,r):
    return sqrt(max(0,(16*w)**2+(24*(1-w))**2+2*r*16*w*24*(1-w))),15-5*w
plot('1.3','期望收益率  Expected return (%)','标准差  Standard deviation (%)',(-.4,24.4),(9.4,15.6),range(0,25,4),range(10,16),
 [((x,tx),c,s,[port(w,r) for w in wset()]) for x,tx,c,s,r in [(387,'ρ = 0.3',green,'',.3),(495,'ρ = +1',blue,'8 4',1),(600,'ρ = −1',red,'4 4',-1)]],
 [(0,12,'(0, 12)',3,-23,red),(16,10,'(16, 10)',-8,17,ink),(24,15,'(24, 15)',-9,-10,ink)])
def port2(w):
    return sqrt(428*w*w-632*w+400),12-4*w
wm=632/856
plot('1.15','期望收益率  Expected return (%)','标准差  Standard deviation (%)',(12,20.4),(7.8,12.2),range(12,21),range(8,13),
 [((336,'有效组合  Efficient'),green,'',[port2(w*wm) for w in wset()]),((521,'低效组合  Dominated'),red,'6 4',[port2(wm+(1-wm)*w) for w in wset(60)])],
 [(20,12,'w = 0%',-14,31,green),(14,8,'w = 100%',13,3,red),(*port2(wm),'最小方差  Minimum variance  (12.91, 9.05)',15,5,ink)])
plot('4.17','养老金净收益率  Net return (%)','基金费前收益率  Gross return (%)',(-20,30),(-25,32),[-20,-10,0,10,20,30],[-20,-10,0,10,20,30],
 [((330,'无费用  No fees'),slate,'7 5',[(-20,-20),(30,30)]),((507,'扣费后  After fees'),green,'',[(-20,-22),(2,0),(30,22.4)])],
 [(2,0,'(2, 0)',15,22,green),(-20,-22,'(−20, −22)',17,9,green),(30,22.4,'(30, 22.4)',-8,34,green)],[(2,0)])
plot('5.3','到期给付  Payoff ($)','到期标的价格  Terminal underlying price ($)',(30,70),(-22,22),range(30,71,5),range(-20,21,10),
 [((355,'看涨  Call'),green,'',[(30,0),(50,0),(70,20)]),((506,'远期  Forward'),red,'8 6',[(30,-20),(70,20)])],
 [(50,0,'(50, 0)',14,21,ink),(40,-10,'(40, −10)',12,25,red),(60,10,'(60, 10)',12,21,ink)])
sx='到期股价  Stock price at expiry ($)'
for num,price,strike,prem,n,m,xs,yl,yt in [('5.9',29,30,5800,200,2000,[20,25,30,35,40],(-7000,16000),[-6000,0,6000,12000]),('5.33',94,95,9400,100,2000,[85,90,95,100,105],(-11000,12000),[-10000,-5000,0,5000,10000])]:
    stock=lambda x:n*(x-price)
    calls=lambda x:m*max(x-strike,0)-prem
    xcross=m*strike/(m-n)
    plot(num,'到期净利润  Profit ($)',sx,(xs[0],xs[-1]),yl,xs,yt,
        [((375,'股票  Shares'),blue,'8 4',pts(stock,xs)),((540,'看涨  Calls'),green,'',pts(calls,xs))],
        [(xcross,stock(xcross),'交点  Crossover  $'+('%g'%round(xcross,2)),-13,-22,ink),(strike,-prem,'−$'+format(prem,','),15,4,green)],[(xcross,stock(xcross))])
plot('5.12','每股利润  Profit per share ($)',sx,(42.5,60),(-3,8),[42.5,45,47.5,50,52.5,55,57.5,60],[-2.5,0,2.5,5,7.5],
    [((463,'看涨多头  Long call'),green,'',[(42.5,-2.5),(50,-2.5),(60,7.5)])],
    [(50,-2.5,'执行价  Strike  $50',-10,-15,ink),(52.5,0,'回本  Break-even  $52.50',15,20,green)],[(52.5,0)])
plot('5.13','每股利润  Profit per share ($)',sx,(48,68),(-9,5),[48,52,56,60,64,68],[-8,-4,0,4],
    [((463,'看跌空头  Short put'),green,'',[(48,-8),(60,4),(68,4)])],
    [(60,4,'执行价  Strike  $60',-17,3,ink),(56,0,'回本  Break-even  $56',15,19,green)],[(60,4),(56,0)])
plot('5.16','到期本金  Redemption ($)','每美元兑换日元数  Yen per US dollar',(40,220),(-70,1100),[40,60,84.5,110,140,169,190,220],range(0,1001,250),
    [((471,'本金  Principal'),green,'',pts(lambda x:max(0,min(1000,2000-169000/x)),[40,84.5]+list(range(85,170))+[220]))],
    [(84.5,0,'(84.5, 0)',14,5,ink),(169,1000,'(169, 1,000)',11,24,ink)],[(169,1000)])
plot('5.34','到期总给付  Redemption ($)','到期油价  Oil price at maturity ($/bbl)',(10,55),(750,3820),range(10,56,5),[1000,1850,2700,3550],
    [((400,'本金 + 价差  Principal + spread'),green,'',[(10,1000),(25,1000),(40,3550),(55,3550)])],
    [(25,1000,'(25, 1,000)',14,4,ink),(40,3550,'(40, 3,550)',-13,4,ink)],[(40,3550)])
def senior(w):
    return [(5,0),(15-w/4,0),(15+w/2,100),(27,100)]
plot('7.15','CDO 优先层损失  Senior CDO loss (%)','底层资产池损失  Underlying pool loss (%)',(5,27),(-4,104),[5,10,12.5,15,20,25],[0,20,40,60,80,100],
    [((x,'w = '+str(w)+'%'),col,s,senior(w)) for x,w,col,s in [(358,20,blue,''),(471,15,green,'9 4'),(585,10,red,'3 5')]],
    [(15,100/3,'(15, 33.33)',12,21,ink)],[(15,100/3)])
