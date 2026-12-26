"""Chapter 16. Recalculate stress VaR and search option portfolios.
Requires NumPy and SciPy. Historical scenarios use ../../lab/indices_usd.csv
when supplied. A small fallback based on Table 12.4 gives the same tail.
"""
from pathlib import Path
import numpy as np
from scipy.special import ndtr
from scipy.optimize import differential_evolution, minimize_scalar


def ranked_tail(stress_losses, stress_prob, decay=None):
    """Historical IDs start at one. Loss amounts in this function are dollars."""
    remaining = 1 - sum(stress_prob)
    path = Path(__file__).resolve().parents[2] / 'lab' / 'indices_usd.csv'
    if path.is_file():
        series = np.loadtxt(path, delimiter=',', skiprows=1, usecols=(1,2,3,4))
        assert series.shape == (501,4)
        losses = -(series[1:]/series[:-1] - 1) @ np.array([4e6,3e6,1e6,2e6])
        ids = np.arange(1,501)
        assert ids[losses.argsort()[-3:]].tolist() == [424,429,427]
    else:
        # All omitted historical losses are below 490,215 and cannot affect this tail.
        ids = np.array([427,429,424,415])
        losses = np.array([922483.8782,858423.4913,653541.4443,490215.0793])
    weights = np.full(ids.size, remaining/500)
    if decay is not None:
        weights = remaining*(1-decay)*decay**(500-ids)/(1-decay**500)
    events = [(loss, p, f'v{i}') for loss,p,i in zip(losses,weights,ids)]
    events.extend((loss,p,f's{i+1}') for i,(loss,p) in enumerate(zip(stress_losses,stress_prob)))
    mass = 0
    for loss,p,name in sorted(events, reverse=True):
        mass += p
        print(f'  {name:>5}  loss {loss:12,.2f}  weight {p:.6%}  cumulative {mass:.6%}')
        if mass > .01:
            return loss
    raise RuntimeError('Insufficient tail mass')


strike = np.array([50,60,40,55])
life = np.array([1,1.5,.8,.5])
rate = .03
barrier = 65.


def calls(spot, sigma, knock_out=False, elapsed=0):
    """Four calls. Continuous monitoring and zero rebate for knock-outs.
    The barrier remains unhit up to the shocked valuation instant.
    """
    t = life - elapsed
    st = sigma*np.sqrt(t)
    df = np.exp(-rate*t)

    def vanilla(s,k):
        d2 = (np.log(s/k) + (rate-.5*sigma**2)*t)/st
        return s*ndtr(d2+st) - k*df*ndtr(d2), ndtr(d2)

    def truncated(s):
        # Discounted payoff of a vanilla call restricted to terminal S below H.
        c,p = vanilla(s,barrier)
        return vanilla(s,strike)[0] - c - (barrier-strike)*df*p

    if not knock_out:
        return vanilla(spot,strike)[0]
    image = (barrier/spot)**(2*rate/sigma**2-1)
    return truncated(spot) - image*truncated(barrier**2/spot)


def search(positions, lower, knock_out=False, elapsed=0):
    """The book keeps time to expiry fixed. elapsed=1/365 tests a day of decay."""
    initial = positions*calls(50,.2,knock_out)

    def mark(pair):
        return calls(*pair,knock_out,elapsed) @ positions

    bounds = [(40.,60.), (lower,.30)]
    optimum = differential_evolution(mark, bounds, seed=1, tol=1e-10)
    candidates = [(optimum.fun, *optimum.x)]
    for vol in [lower,.30]:
        edge = minimize_scalar(lambda s: mark((s,vol)), bounds=(40,60), method='bounded')
        candidates.append((edge.fun, edge.x, vol))
        candidates.extend((mark((s,vol)),s,vol) for s in (40,60))
    best,spot,sigma = min(candidates)
    # Independent 801 x 201 grid check includes the four corners.
    x,y = np.meshgrid(np.linspace(40,60,801),np.linspace(lower,.30,201))
    grid = calls(x[...,None],y[...,None],knock_out,elapsed) @ positions
    index = np.unravel_index(grid.argmin(),grid.shape)
    assert best <= grid[index]+1e-6
    print('  Initial marks', initial, 'sum', initial.sum())
    print(f'  Grid minimum {grid[index]:.6f} at {x[index]:.6f}, {y[index]:.6%}')
    print(f'  Optimized minimum {best:.6f} at {spot:.6f}, {sigma:.6%}')
    print(f'  Loss in table units {initial.sum()-best:.6f}')


if __name__ == '__main__':
    print('16.8 Equal weights plus seven stress scenarios')
    value = ranked_tail([4e5,6e5,7e5,1e6,1.1e6,1.3e6,1.4e6],
                        [.005,.005,.002,.002,.0005,.0005,.0005])
    print('  VaR ($)', value)
    original = np.array([250,-125,-75,-50])
    print('Example 16.1 baseline')
    search(original, .10)
    print('16.9 Changed weights')
    search(np.array([200,-70,-120,-60]), .10)
    print('16.10a American call with no dividends at a positive rate')
    search(original, .18)
    print('16.10b Continuously monitored up-and-out call')
    search(original, .18, True)
    print('16.9 and 16.10 optional sensitivity to a day of time decay')
    search(np.array([200,-70,-120,-60]), .10, elapsed=1/365)
    search(original, .18, elapsed=1/365)
    search(original, .18, True, elapsed=1/365)
    losses = [4e5,7e5,9e5,1.05e6,1.2e6]
    probabilities = [.005,.002,.002,.0005,.0005]
    print('Example 16.2 baseline')
    base = ranked_tail(losses,probabilities)
    print('16.11 EWMA plus the five stress scenarios of Example 16.2')
    result = ranked_tail(losses,probabilities,.995)
    print(f'  VaR ${result:,.2f}, change from unrounded data ${result-base:,.2f}')
