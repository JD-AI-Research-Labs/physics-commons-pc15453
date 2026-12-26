"""Finite spot checks for PC-15453 using exact rational arithmetic."""
from fractions import Fraction as F
from itertools import combinations, product


def require(test):
    if not test:
        raise ArithmeticError("check failed")


def constants():
    # The series for exp(x) is bounded by 1/(1-x) for 0 <= x < 1.
    s = F(1, 10)
    q = s / (1-s)
    factor = 1 / (1-2*s)
    require(F(3, 2)*factor*2*q/(1-q)**3 < F(3, 5))
    require(F(9, 10)*factor*3*q/(1-q)**3 < F(3, 5))
    require(s*factor*q/(1-q)**2 < F(3, 5))
    require((1+s)*F(3, 5)/(1-2*s-s/(1-s)) == F(297, 310))
    s = F(1, 40)
    q = s / (1-s)
    factor = 1 / (1-2*s)
    require(factor*2*q/(1-q)**3 < F(1, 15))
    require(s*factor*q/(1-q)**2 < F(1, 15))

    # Bounding the two-link terms.
    h = F(64, 1000)
    d = F(1001, 1000)
    gap = F(999, 1000)**2-h**2
    require((d*d+h*h)/gap**2 < F(11, 10))
    require(4*h*d/gap**2 < F(3, 10))
    require(3*h*h/gap**2 < F(2, 100))
    p = F(1, 10**6)
    require(F(2, 1000)*3/(1-p)**2 < F(1, 100))
    require(4/(1-p)**2 < F(401, 100))
    # tanh(K - 0.095) for sinh(K)^2 = 10
    # exp(2K) = 21 + 2 sqrt(110) > 41, exp(-0.19) >= 0.81.
    r = 41*F(81, 100)
    require((r-1)/(r+1) > F(94, 100))
    print("rational constants checked")


def conductance(n, edges, u, v):
    # Ground v, send one unit of current from u, invert its voltage.
    vertices = [i for i in range(n) if i != v]
    cols = {x: i for i, x in enumerate(vertices)}
    mat = [[F(0)]*n for _ in vertices]
    mat[cols[u]][-1] = F(1)
    for x, y, t in edges:
        g = t*t / (1-t*t)
        for i, j in [(x, y), (y, x)]:
            if i != v:
                mat[cols[i]][cols[i]] += g
                if j != v:
                    mat[cols[i]][cols[j]] -= g
    for i, row in enumerate(mat):
        divisor = row[i]
        row[:] = [z/divisor for z in row]
        for j, other in enumerate(mat):
            if i != j:
                other[:] = [x-other[i]*y for x, y in zip(other, row)]
    return 1/mat[cols[u]][-1]


def correlations(n, edges, tests):
    states = []
    for sigmas in product((-1, 1), repeat=n):
        terms = [(t.denominator, t.numerator*sigmas[i]*sigmas[j])
                 for i, j, t in edges]
        observables = [sigmas[i]*sigmas[j] for i, j in tests]
        states.append((terms, observables))
    for signs in product((-1, 1), repeat=len(edges)):
        numerators = [0]*len(tests)
        denominator = 0
        for terms, observables in states:
            weight = 1
            for sign, (b, a) in zip(signs, terms):
                weight *= b+sign*a
            denominator += weight
            for i, val in enumerate(observables):
                numerators[i] += val*weight
        yield [F(z, denominator) for z in numerators]


def check(name, n, edges, tests, blocks=False):
    data = list(correlations(n, edges, tests))
    ratios = []
    for (u, v), values in zip(tests, zip(*data)):
        c = conductance(n, edges, u, v)
        q = sum(x*x for x in values)/len(values)
        ratios.append(q/((1-q)*c))
        require(ratios[-1] <= 1)
        if blocks:
            require(q <= F(3, 5)*c)
            for a in [F(0), F(1, 3), F(99, 100)]:
                def phi(x):
                    return (a+x)/(1+a*x)
                i = sum((phi(x)-phi(-x))**2/4 for x in values)
                s = sum(1-phi(x)**2 for x in values)
                require(i <= F(297, 310)*c*s)
    print(name, "signs", len(data), "pairs", len(tests),
          "max odds/conductance", round(float(max(ratios)), 10))


def main():
    constants()
    # Vertical dimers in a two-by-three ladder. Test every terminal pair.
    w = F(1, 32)
    edges = [(0, 3, F(99, 100)), (1, 4, F(1, 7)), (2, 5, F(1, 8)),
             (0, 1, w), (1, 2, w), (3, 4, w), (4, 5, w)]
    check("ladder", 6, edges, list(combinations(range(6), 2)))
    # Quotient with five links, A={0,1}, B={4,5}, interiors {2},{3}.
    z = F(1, 6)
    edges = [(0, 1, F(7, 8)), (4, 5, F(1, 10)), (0, 2, z), (1, 3, z),
             (2, 3, z), (2, 4, z), (3, 5, z)]
    check("blocks", 6, edges, list(product([0, 1], [4, 5])), blocks=True)


if __name__ == "__main__":
    main()
