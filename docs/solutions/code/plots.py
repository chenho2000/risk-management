"""Optional figures for 9.18 and 9.19. Run in a writable folder containing markets.py."""
from pathlib import Path
import numpy as np
from scipy.stats import norm,t
from markets import vasicek
out=Path(__file__).resolve().parent
ink='#143542';teal='#086e61';orange='#b3411a';line='#c8d9d8'
def begin(w,h,title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Helvetica,Arial,sans-serif" fill="{ink}"><title>{title}</title><rect width="100%" height="100%" fill="#fff"/>']
def text(x,y,s,size=17,color=ink,anchor='middle',weight=400):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}">{s}</text>')
def seg(x,y,u,v,c=line,w=1,dash='none'):
    svg.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def save(name):
    (out/(name+'.svg')).write_text(''.join(svg)+'</svg>',encoding='utf-8')
rng=np.random.default_rng(619)
x,z=rng.standard_normal((2,5000))
y=.5*x+np.sqrt(.75)*z
scale=np.sqrt(4/rng.chisquare(4,5000))
svg=begin(1040,586,'9.18 • t(4) margins, ρ = 0.5, 5000 draws per panel')
cut=t.ppf(.99,4)
for ox,a,b,label in [(280,x*scale,y*scale,'Bivariate t, 4 df'),(790,t.ppf(norm.cdf(x),4),t.ppf(norm.cdf(y),4),'Gaussian copula, t(4) margins')]:
    oy=284
    text(ox,27,label,22,ink,'middle',600)
    text(ox,52,'Joint bottom 1%   %d     •     Joint top 1%%   %d'.replace('1% ','1%% ')%(np.sum((a< -cut)&(b< -cut)),np.sum((a>cut)&(b>cut))),17,orange)
    for n in (-12,-8,-4,0,4,8,12):
        X=ox+18*n
        Y=oy-18*n
        seg(X,oy-216,X,oy+216,line if n else '#749890')
        seg(ox-216,Y,ox+216,Y,line if n else '#749890')
        text(X,oy+238,str(n),16)
        text(ox-225,Y+5,str(n),16,ink,'end')
    for sign in (-1,1):
        X=ox+18*sign*cut
        Y=oy-18*sign*cut
        seg(X,oy-216,X,oy+216,orange,1.3,'6 5')
        seg(ox-216,Y,ox+216,Y,orange,1.3,'6 5')
    red=((a< -cut)&(b< -cut))|((a>cut)&(b>cut))
    display=(np.abs(a)<=12)&(np.abs(b)<=12)
    for select,color,width,opacity in [(~red,teal,2.6,.60),(red,orange,5.5,1)]:
        keep=select&display
        d=''.join('M%.1f %.1fh.05'%(ox+18*i,oy-18*j) for i,j in zip(a[keep],b[keep]))
        svg.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" opacity="{opacity}" stroke-linecap="round"/>')
    text(ox,oy+264,'V1 × V2    •    %d of 5,000 outside view'%np.sum(~display),16)
text(520,577,'ρ = 0.50    /    Dashed lines at ±3.747    /    Joint tail counts use all 5,000 pairs',17,teal)
save('9.18')
svg=begin(980,430,'9.19 • Vasicek default-rate quantile, PD = 1.2%, 99.97% confidence')
text(78,32,'Default rate at 99.97% confidence   •   PD = 1.2%',22,ink,'start',600)
X=lambda x:78+850*x
Y=lambda y:362-300*y
for k in range(6):
    p=k/5
    seg(X(p),Y(0),X(p),Y(1))
    seg(X(0),Y(p),X(1),Y(p))
    text(X(p),389,f'{p:.1f}')
    text(65,Y(p)+5,f'{p:.0%}',17,ink,'end')
ps=np.linspace(0,.999999,500)
d='M'+' L'.join('%.2f %.2f'%(X(i),Y(j)) for i,j in zip(ps,vasicek(.012,ps,.9997)))
svg.append(f'<path d="{d}" fill="none" stroke="{teal}" stroke-width="4"/>')
for p in [.1,.2,.5,.8]:
    q=vasicek(.012,p,.9997)
    svg.append(f'<circle cx="{X(p)}" cy="{Y(q)}" r="5" fill="{orange}"/>')
    text(X(p)+13,Y(q)+21,f'{q:.2%}',18,orange,'start',600)
text(500,420,'Copula correlation ρ',18)
save('9.19')
