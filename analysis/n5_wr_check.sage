# F33: recheck the telescoping identity from results/analysis/n5_egf_telescoper.json,
# without recomputing the kernel:
#     u(K+1) M_S(K) - u(K) = sum_i p_i(x) c_i(K, x)   exactly in Q(K, x)^6,
# and u(0, x) = 0 (no boundary term). Together with u being polynomial in K and x
# (so (u.V)_M -> 0 x-adically), this gives P(E) = 0 for the EGF E of N_5.
# Run in WSL: sage analysis/n5_wr_check.sage
import json, time
t0 = time.time()
exec(preparse(open("analysis/n5_wr_telescope.sage").read().split("if __name__")[0]))
J = json.load(open("results/analysis/n5_egf_telescoper.json"))
p = [Fk(sage_eval(s_, locals={"x": x})) for s_ in J["P_coeffs_in_x"]]
U = [[Fk(sage_eval(s_, locals={"x": x})) for s_ in row] for row in J["u_coeffs"]]
u = vector(Fk, [sum(U[j][d] * K^d for d in range(len(U[j]))) for j in range(6)])
assert all(Rk(e.denominator()) == 1 for e in u), "u is not polynomial"
cs = chain(len(p) - 1)
lhs = vector(Fk, [e.subs(K=K + 1) for e in u]) * MS - u
rhs = sum(p[i] * cs[i] for i in range(len(p)))
print("identity:", lhs == rhs, "; u(0, x) = 0:", all(e.subs(K=0) == 0 for e in u),
      "; P order %d (%.0fs)" % (len(p) - 1, time.time() - t0))
assert lhs == rhs and all(e.subs(K=0) == 0 for e in u)
