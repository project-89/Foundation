import time, json, deep_substrate as ds
t=time.time()
print("=== FULL FAIRNESS GUARDS AT L=96 (verdict scale; FIXED eigvec gate + shared dense corroborators) ===", flush=True)
gp, g = ds.assert_fairness_guards(96, ds.OP_BETA, verbose=True)
sm = ds.anti_smuggling_asserts(g)
print("G_DEG",g['G_DEG_pass'],"G_MEAN",g['G_MEAN_pass'],"G_SIGN",g['G_SIGN_pass'],
      "NPD_ladder_realized",g['npd_ladder_realized'],"-> guards all_pass",gp, flush=True)
print("anti-smuggling all_pass:", sm['all_pass'], "npd_matches_target:", sm['npd_matches_target'], flush=True)
print("elapsed %.1fs"%(time.time()-t), flush=True)
