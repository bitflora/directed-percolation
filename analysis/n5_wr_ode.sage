# F33, second half: from the telescoping identity to a proof that the guessed
# ODE P_g of F30 annihilates G(t) = sum N_5(L) t^L.
#
# 1. sum_{K=0}^{M} P W_K = (u.V)_{M+1} - (u.V)_0, and (u.V)_{M+1} -> 0 x-adically
#    (V_M = O(x^(5M+15)); u has bounded x-denominators, printed below), so
#    P(E) = h := -(u.V)_0, an explicit element of the rank-6 module at K = 0.
# 2. Z := the minimal operator of h in that module (order <= 6); L_E = Z P kills E.
# 3. [x^m] L_E(E) = 0 for every m >= 0 gives a recurrence for N valid for all m >= 0
#    (N_n = 0 for n < 0); it is turned into an ODE L_G with L_G(G) = r(t), a
#    polynomial computed exactly, and L_G2 = (r D - r') L_G kills G.
# 4. A := L_G2.annihilator_of_associate(P_g) kills P_g(G). P_g(G) = O(t^V) is
#    checked from the exact N_5(L), L <= 1500. A nonzero power-series solution of A
#    has valuation equal to an integer root of A's indicial polynomial at 0, so if
#    every such root is < V, then P_g(G) = 0.
# Run in WSL: sage analysis/n5_wr_ode.sage TEL.sobj
import sys, json, time
t0 = time.time()
exec(preparse(open("analysis/n5_wr_telescope.sage").read().split("if __name__")[0]))
load("analysis/n5_load.sage")
p, U = load(sys.argv[1])
rho = len(p) - 1
u = vector(Fk, [sum(U[j][d] * K^d for d in range(len(U[j]))) for j in range(6)])
print("u: x-denominator", factor(lcm([Rk(e.denominator()) for e in u])), flush=True)
print("P: order %d; coefficient denominators %s" % (rho, factor(lcm([Rk(e.denominator()) for e in p]))), flush=True)

Qx.<xx> = QQ[]
def univ(e):
    """element of Q(x) inside Fk -> Frac(Q[xx])."""
    n_, d_ = Rk(e.numerator()), Rk(e.denominator())
    cv = lambda q: sum(QQ(cf) * xx^m[1] for m, cf in q.dict().items() if m[0] == 0) if all(m[0] == 0 for m in q.dict()) else None
    a, b = cv(n_), cv(d_)
    assert a is not None and b is not None
    return a / b
Ax.<Dxx> = OreAlgebra(Qx); Dx = Dxx
pd = lcm([univ(e).denominator() for e in p])
Pp = sum(Qx(univ(e) * pd) * Dx^i for i, e in enumerate(p))

# --- 1-2. h = -(u.V)_0 times pd, and its annihilator Z
M0 = MD.apply_map(lambda e: e.subs(K=0))
w = -pd(x) * vector(Fk, [e.subs(K=0) for e in u])
vs = [w]
while True:
    M_ = matrix(Fk, vs)
    if M_.rank() < len(vs):
        break
    vs.append(vector(Fk, [e.derivative(x) for e in vs[-1]]) + vs[-1] * M0)
z = len(vs) - 1
if z == 0:
    assert w == 0
    print("u(0, x) = 0: the boundary term vanishes, P(E) = 0 directly", flush=True)
    Z = Ax(1)
else:
    coef = matrix(Fk, vs[:z]).solve_left(vs[z])
    dz = lcm([e.denominator() for e in coef])
    Z = Qx(univ(dz)) * Dx^z - sum(Qx(univ(coef[i] * dz)) * Dx^i for i in range(z))
LE = Z * Pp
LE = LE.parent()([c / gcd(LE.coefficients()) for c in LE.coefficients(sparse=False)])
print("Z: order %d; L_E = Z P: order %d, degree %d (%.0fs)" % (z, LE.order(), LE.degree(), time.time() - t0), flush=True)

# sanity: L_E kills the EGF series
Nv = [ZZ(v) for v in json.load(open("results/analysis/n5_values1500.json"))["N"]]
S.<ss> = PowerSeriesRing(QQ, default_prec=300)
Eser = S([QQ(Nv[L]) / factorial(L) for L in range(300)], 300)
res = sum(LE.coefficients(sparse=False)[i](ss) * Eser.derivative(i) for i in range(LE.order() + 1))
print("L_E(E) = O(x^%s) on 300 terms" % res.valuation(), flush=True)

# --- 3. recurrence for N, valid for all m >= 0: sum_{i,j} l_ij m^(j falling) N_{m-j+i} = 0
Rn.<n> = QQ[]
terms = {}
for i, ci in enumerate(LE.coefficients(sparse=False)):
    for j, l in enumerate(ci.list()):
        if l:
            s_ = i - j
            terms[s_] = terms.get(s_, Rn(0)) + l * prod(n - a for a in range(j))
smin, smax = min(terms), max(terms)
print("recurrence for N: shifts %d..%d" % (smin, smax), flush=True)
def recval(m):
    return sum(q(m) * (Nv[m + s_] if m + s_ >= 0 else 0) for s_, q in terms.items())
bad = [m for m in range(0, 1500 - smax) if recval(m) != 0]
print("recurrence checked on m = 0..%d: %s" % (1499 - smax, "ok" if not bad else bad[:5]), flush=True)
assert not bad

# OGF: sum_m q_s(m) N_{m+s} t^(m+s) = q_s(theta - s)(G - sum_{n<s} N_n t^n); multiply by t^smax
Pt.<t> = QQ[]
At.<Dt> = OreAlgebra(Pt)
theta = t*Dt
def q_of_theta(q, s_):
    return sum(c * (theta - s_)^e for e, c in enumerate(q.list()))
LG = sum(At(t^(smax - s_)) * q_of_theta(q, s_) for s_, q in terms.items())
r = Pt(0)
for s_, q in terms.items():
    if s_ > 0:
        poly = sum(Nv[k] * t^k for k in range(s_))
        r += t^(smax - s_) * q_of_theta(q, s_)(poly)
print("L_G: order %d, degree %d; L_G(G) = r with deg r = %s" % (LG.order(), LG.degree(), r.degree() if r else "-oo"), flush=True)
LG2 = (r*Dt - r.derivative()) * LG if r != 0 else LG
LG2 = LG2.parent()([c / gcd(LG2.coefficients()) for c in LG2.coefficients(sparse=False)])
Gs = PowerSeriesRing(QQ, "tt", default_prec=400)
Gser = Gs([QQ(v) for v in Nv[:400]], 400)
chk = sum(LG2.coefficients(sparse=False)[i](Gs.gen()) * Gser.derivative(i) for i in range(LG2.order() + 1))
print("L_G2: order %d, degree %d; L_G2(G) = O(t^%s) on 400 terms (%.0fs)" % (LG2.order(), LG2.degree(), chk.valuation(), time.time() - t0), flush=True)

# --- 4. the guessed ODE
Pg0 = load_n5_ode()
Pg = sum(At(Pt(c)) * Dt^i for i, c in enumerate(Pg0.coefficients(sparse=False)))
A_ = LG2.annihilator_of_associate(Pg)
print("annihilator of P_g(G): order %d, degree %d (%.0fs)" % (A_.order(), A_.degree(), time.time() - t0), flush=True)
ind = A_.indicial_polynomial(t)
iroots = sorted(set(z_ for z_, _ in ind.roots(ZZ)))
print("integer roots of its indicial polynomial at 0:", iroots, flush=True)
NB = 1500
Gfull = PowerSeriesRing(QQ, "T", default_prec=NB)
Gf = Gfull([QQ(v) for v in Nv[:NB]], NB)
Q_ = sum(Pg.coefficients(sparse=False)[i](Gfull.gen()) * Gf.derivative(i) for i in range(Pg.order() + 1))
val = Q_.valuation()
prec = Q_.prec()
print("P_g(G) = O(t^%s) (known to precision %s)" % (val, prec), flush=True)
ok = (val == oo or val >= prec) and (not iroots or max(iroots) < prec)
print("PROVED: P_g(G) = 0" if ok else "NOT proved", flush=True)
assert ok
