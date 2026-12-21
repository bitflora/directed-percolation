# F33: export the telescoper P (an ODE for the EGF of N_5) and the certificate u
# from n5_wr_telescope.sage to JSON, so that the identity
#     u(K+1) M_S(K) - u(K) = sum_i p_i(x) c_i(K, x)
# can be rechecked without recomputing the kernel (n5_wr_check.sage).
# Run in WSL: sage analysis/n5_wr_export.sage TEL.sobj
import sys, json
p, U = load(sys.argv[1])
J = {"P_coeffs_in_x": [str(c) for c in p],
     "u_coeffs": [[str(c) for c in row] for row in U],
     "note": "P = sum_i P_coeffs_in_x[i] * D_x^i; u_j = sum_d u_coeffs[j][d] * K^d; basis V_r = f^r f'^(5-r), f = T_{K+4}"}
json.dump(J, open("results/analysis/n5_egf_telescoper.json", "w"))
print("written")
