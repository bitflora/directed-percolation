# Export the proved ODE for G(t) = sum N_3(L) t^L (from /tmp/n3_deq.sobj) to JSON.
import json
deq = load("/tmp/n3_deq.sobj")
coeffs = [[str(c) for c in p.list()] for p in deq.coefficients(sparse=False)]
json.dump({"variable": "t", "operator": "sum_i c_i(t) D_t^i",
           "coefficients_low_to_high": coeffs}, open("results/analysis/n3_ode.json", "w"), indent=1)
print("order", deq.order(), "degree", deq.degree())
