"""Chapter 19. Rebuild the transition matrices using the sixth-edition Table 19.1.
Run with --svg to create three bilingual exhibits in the working directory.
Dependencies: numpy and scipy.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import fractional_matrix_power
from scipy.stats import binom, norm

ratings = 'AAA AA A BBB BB B CCC/C D'.split()
# Table 19.1 (p.415), percentage points, NR already adjusted.
annual = np.array([
    [89.85, 9.35, 0.55, 0.05, 0.11, 0.03, 0.05, 0.00],
    [0.50, 90.76, 8.08, 0.49, 0.05, 0.06, 0.02, 0.02],
    [0.03, 1.67, 92.61, 5.23, 0.27, 0.12, 0.02, 0.05],
    [0.00, 0.10, 3.45, 91.93, 3.78, 0.46, 0.11, 0.17],
    [0.01, 0.03, 0.12, 5.03, 86.00, 7.51, 0.61, 0.70],
    [0.00, 0.02, 0.08, 0.17, 5.18, 85.09, 5.66, 3.81],
    [0.00, 0.00, 0.12, 0.20, 0.65, 14.72, 50.90, 33.42],
    [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 100.00]
]) / 100

# Table 9.6, 1981 through 2020 in chronological order.
default_pct = np.array([
    .15, 1.22, .77, .93, 1.13, 1.74, .95, 1.39, 1.79, 2.74,
    3.26, 1.50, .60, .63, 1.05, .51, .63, 1.28, 2.15, 2.48,
    3.79, 3.60, 1.93, .78, .60, .48, .37, 1.80, 4.19, 1.21,
    .80, 1.14, 1.06, .69, 1.36, 2.09, 1.21, 1.03, 1.30, 2.74
])

def power(t):
    # Appendix J, using the printed data with no prior row rescaling.
    eigenvalues, X = np.linalg.eig(annual)
    P = np.real_if_close((X * (eigenvalues ** t)) @ np.linalg.inv(X))
    np.testing.assert_allclose(P, fractional_matrix_power(annual, t), atol=1e-12)
    return P

def nonnegative(P):
    # Pragmatic probability repair for scenario generation.
    Q = np.maximum(0, P)
    return Q / Q.sum(axis=1, keepdims=True)

def transition_table(question, title, P):
    """Create a standalone vector table. Input percentages must sum to about 100."""
    items = ['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="488" viewBox="0 0 920 488" role="img">',
             f'<title>{title}</title>',
             '<rect x="0" y="0" width="920" height="488" fill="white" rx="12"/>',
             '<g font-family="Arial, PingFang SC, sans-serif" fill="#183447">']
    def add(x, y, s, size=18, color='#183447', weight=400, anchor='middle'):
        items.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')
    add(26, 38, title, 23, weight=600, anchor='start')
    add(894, 37, '单位 / Unit     %', 17, '#33655c', 600, 'end')
    items.append('<rect x="19" y="56" width="882" height="46" fill="#143952" rx="5"/>')
    for j, name in enumerate(['起 → 终'] + ratings):
        add(68 + 98*j, 86, name, 17, 'white', 600)
    for i,row in enumerate(P):
        y=102+i*42
        if i % 2 == 0:
            items.append(f'<rect x="19" y="{y}" width="882" height="42" fill="#f0f5f7"/>')
        add(68, y+28, ratings[i], 17, weight=600)
        for j,value in enumerate(row):
            x=166+j*98
            if i == j:
                items.append(f'<rect x="{x-46}" y="{y+3}" width="92" height="36" rx="5" fill="#d6eee8"/>')
            add(x,y+28, f'{value:.2f}', 19, '#0a6559' if i==j else '#1a394a',600 if i==j else 400)
    add(26, 470, '行是起始评级，列是期末评级。    Rows give initial ratings and columns give ending ratings.', 16, '#526b78', 400, 'start')
    items.append('</g></svg>')
    Path(question + '.svg').write_text('\n'.join(items),encoding='utf-8')

if __name__ == '__main__':
    np.set_printoptions(precision=7, suppress=True)
    print('19.2 monthly BBB replacement, exactly one default and at least one default',
          12*.0001*.9999**11, 1-.9999**12)
    print('  Exactly one migration to BB in the same example',12*.0035*.9965**11)
    for q, t, title in [('19.3', 2., '两年迁移矩阵   /   Two-year transitions'),
                        ('19.4', .5, '半年迁移矩阵   /   Six-month transitions'),
                        ('19.11', 1.25, '十五个月迁移矩阵   /   Fifteen-month transitions')]:
        P = power(t)
        Q = nonnegative(P)
        print(q,'raw matrix power, %',P*100, 'raw row sums, %',P.sum(axis=1)*100,sep='\n')
        print('for use as probabilities, %',Q*100,sep='\n')
        if '--svg' in sys.argv:
            transition_table(q,title,100*Q)
    tails=binom.sf(5,100,[.005,.01,.015])
    print('19.6',tails[1],'19.7',tails[0],tails[2],tails[::2].mean(),tails[::2].mean()/tails[1])
    x,y = default_pct[:-1],default_pct[1:]
    print('19.8 1981 through 2020 lag-one Pearson',np.corrcoef(x,y)[0,1])
    d = default_pct-default_pct.mean()
    print('lag-one ACF using one mean and full norm',d[1:]@d[:-1]/(d@d))
    p=annual[2,3:].sum()
    print('19.9',p,100*np.exp(-.05)*p,100/1.05*p)
    m=nonnegative(power(1/12))[:3,:3]
    event=1-np.linalg.matrix_power(m,12)[2].sum()
    print('19.9 monthly monitoring',event,100*event*np.exp(-.05))
    print('19.9 matched monthly end point', np.linalg.matrix_power(nonnegative(power(1/12)),12)[2,3:].sum())
    z=(norm.ppf(.01)+np.sqrt(.2)*norm.ppf(.995))/np.sqrt(.8)
    print('19.10',norm.ppf(.01),norm.ppf(.995),z,norm.cdf(z),norm.cdf(z)*6e6)
