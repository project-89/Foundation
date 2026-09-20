"""Bounded rational Phase I; certificates checked independently of its tableau."""
from fractions import Fraction as F


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_primal(a, b, x):
    return (len(a) == len(b) and all(len(row) == len(x) for row in a)
            and all(v >= 0 for v in x)
            and all(sum(v * w for v, w in zip(row, x)) <= rhs
                    for row, rhs in zip(a, b)))


def check_dual(a, b, weights):
    if not a or len(a) != len(b) or len(weights) != len(b) or any(v < 0 for v in weights):
        return False
    n = len(a[0])
    if any(len(row) != n for row in a):
        return False
    return (all(sum(weights[i] * a[i][j] for i in range(len(b))) >= 0 for j in range(n))
            and sum(v * w for v, w in zip(weights, b)) < 0)


def solve(a, b, bounds=lambda: None, pivot_limit=1000, bit_limit=8192):
    """Ax<=b,x>=0. Feasibility only. Bland rule, exact row-operation provenance."""
    require(a and len(a) == len(b) and len(a[0]) > 0, "LP shape")
    m, n = len(b), len(a[0])
    require(all(len(row) == n for row in a), "LP row shape")
    require(all(type(v) is F for row in a for v in row) and all(type(v) is F for v in b),
            "LP requires rational inputs")
    negatives = [i for i, rhs in enumerate(b) if rhs < 0]
    total = n + m + len(negatives)
    artificial = {row: n + m + j for j, row in enumerate(negatives)}
    cost = [F(int(j >= n + m)) for j in range(total)]
    table, transform, basis = [], [], []
    for i, (row, rhs) in enumerate(zip(a, b)):
        sign = -1 if rhs < 0 else 1
        eq = [v * sign for v in row] + [F(0)] * (total - n) + [rhs * sign]
        eq[n + i] = F(sign)
        if i in artificial:
            eq[artificial[i]] = F(1)
        table.append(eq)
        transform.append([F(sign if i == j else 0) for j in range(m)])
        basis.append(artificial.get(i, n + i))
    for pivots in range(pivot_limit + 1):
        bounds()
        if any(max(abs(v.numerator).bit_length(), v.denominator.bit_length()) > bit_limit
               for row in table + transform for v in row):
            return {"status": "unresolved", "reason": "rational_bit_limit", "pivots": pivots}
        costly = [i for i, basic in enumerate(basis) if cost[basic]]
        reduced = [cost[j] - sum((cost[basis[i]] * table[i][j] for i in costly), F(0))
                   for j in range(total)]
        entering = next((j for j, v in enumerate(reduced) if v < 0), None)
        if entering is None:
            value = sum((cost[basis[i]] * table[i][-1] for i in costly), F(0))
            require(value >= 0, "negative artificial objective")
            if value == 0:
                x = [F(0)] * n
                for i, basic in enumerate(basis):
                    if basic < n:
                        x[basic] = table[i][-1]
                return {"status": "feasible", "primal": x, "pivots": pivots, "objective": value}
            weights = [-sum((cost[basis[i]] * transform[i][j] for i in costly), F(0))
                       for j in range(m)]
            return {"status": "infeasible", "dual": weights, "pivots": pivots, "objective": value}
        if pivots == pivot_limit:
            return {"status": "unresolved", "reason": "pivot_limit", "pivots": pivots}
        candidates = [i for i in range(m) if table[i][entering] > 0]
        require(candidates, "unbounded Phase I is instrument failure")
        leaving = min(candidates, key=lambda i: (table[i][-1] / table[i][entering], basis[i]))
        pivot = table[leaving][entering]
        table[leaving] = [v / pivot for v in table[leaving]]
        transform[leaving] = [v / pivot for v in transform[leaving]]
        for i in range(m):
            if i == leaving or not table[i][entering]:
                continue
            scale = table[i][entering]
            table[i] = [v - scale * w for v, w in zip(table[i], table[leaving])]
            transform[i] = [v - scale * w for v, w in zip(transform[i], transform[leaving])]
        basis[leaving] = entering
