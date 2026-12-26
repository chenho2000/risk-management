"""Chapter 14 numerical checks. Rates are decimals unless explicitly labeled bp.
NumPy and SciPy are the only dependencies. Monetary units follow each question.
"""
import numpy as np
from scipy.stats import norm


def coupon_bond(years, coupon, y, shock, continuous):
    """Annual cash flows per 100 face, with price derivatives for the quoted yield."""
    t = np.arange(1, years + 1)
    cf = coupon + 100 * (t == years)

    def pv(rate):
        return cf * (np.exp(-t * rate) if continuous else (1 + rate)**(-t))

    v = pv(y)
    price = v.sum()
    macaulay = t @ v / price
    duration = macaulay if continuous else macaulay / (1 + y)
    # Under annual compounding the second derivative uses t(t+1)/(1+y)^2.
    weights = t**2 if continuous else t * (t + 1) / (1 + y)**2
    convexity = weights @ v / price
    first = -price * duration * shock
    second = first + 0.5 * price * convexity * shock**2
    new_price = pv(y + shock).sum()
    print(f'  PV by year {v}, total {price:.6f}')
    print(f'  Macaulay {macaulay:.6f}, modified {duration:.6f}, convexity {convexity:.6f}')
    print(f'  P&L linear {first:.6f}, quadratic {second:.6f}, exact {new_price-price:.6f}')
    print(f'  New price {new_price:.6f}')


def zero_portfolio(t, face):
    v = face * np.exp(-t * .1)
    w = v / v.sum()
    duration = t @ w
    convexity = (t**2) @ w
    print(f'  PV {v.sum():.6f}, weights {w}, D {duration:.6f}, C {convexity:.6f}')
    for h in [.001, .05]:
        exact = w @ np.exp(-t * h) - 1
        approx = -duration * h + convexity * h**2 / 2
        print(f'  Shock {h:.2%}, return {exact:.6%}, quadratic {approx:.6%}')
    return duration, convexity


def factor_risk(delta):
    # Tables 14.3 and 14.4. Maturities 1, 2, 3, 5, 7, 10, 20 and 30 years.
    loadings = np.array([
        [.083, -.242, .685], [.210, -.465, .376], [.286, -.467, .006],
        [.386, -.315, -.332], [.430, -.099, -.349], [.428, .119, -.153],
        [.426, .394, .172], [.411, .478, .323],
    ])
    factors = delta @ loadings
    vol = factors * np.array([11.54, 3.55, 1.78])
    sd = np.sqrt(np.cumsum(vol**2))
    print('  Factor exposures ($m/bp)', factors)
    print('  Scaled exposures ($m)', vol)
    print('  Variance shares', vol**2 / sum(vol**2))
    print('  SD for 1, 2 and 3 factors ($m)', sd)
    print('  99% VaR for 1, 2 and 3 factors ($m)', sd * norm.ppf(.99))


if __name__ == '__main__':
    print('14.1 NII changes ($bn)', (5-15) * .01 * np.arange(1, 4))
    print('14.4 Bucket sensitivities ($/bp)', 50000 * np.array([3, 2]) / 5)
    variance = 70**2 + 64**2 + 2*.8*70*64
    sd = np.sqrt(variance * 5)
    print('14.5 Five-day SD and ES ($000)', sd, sd*norm.pdf(norm.ppf(.98))/.02)
    for q, args in [('14.7', (5, 8, .11, -.002, True)),
                    ('14.8', (5, 8, .11, -.002, False)),
                    ('14.9', (6, 5, .04, .01, True))]:
        print(q)
        coupon_bond(*args)
    partial = np.array([.2, .6, .9, 1.6, 2., -2.1, -3.])
    print('14.12 Dollar P&L', -1e7 * partial @ np.array([10,8,7,6,5,3,1]) * 1e-4)
    print('14.16 Breakeven rise in bp', 1e4 * 2 * .12 / .70 / (35-10))
    print('14.17 A then B')
    da, ca = zero_portfolio(np.array([1,10]), np.array([2000,6000]))
    db, cb = zero_portfolio(np.array([5.95]), np.array([5000]))
    print('14.18 Return gap components in percentage points',
          100*(db-da)*.05, 100*.5*(ca-cb)*.05**2)
    print('14.19 Twist coefficient', -partial @ np.array([9,8,7,6,5,3,0]))
    print('14.20')
    factor_risk(np.array([5,-3,-1,2,5,7,8,1]))
    print('14.21')
    factor_risk(np.array([0,10,4,-8,-7,2,0,0]))
    cf = np.array([5,105,100,-5,-105])
    print('14.22 One-bp dollar coefficients before discount', -100*np.arange(1,6)*cf)
    print('14.23 VaR ($)', 6e6 * 5.2 * .0009 * np.sqrt(20) * norm.ppf(.9))
