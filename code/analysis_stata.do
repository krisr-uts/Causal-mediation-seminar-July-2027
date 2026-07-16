* Causal mediation — early palliative care -> HADS depression -> FACT-G QoL
* Regression-based (VanderWeele) estimator.   ssc install paramed / med4way
import delimited "palliative_mediation.csv", clear

* --- Primary worked example: paramed (labels map 1:1 to regmedint) ---
paramed factg, avar(treat) mvar(hads_dep) cvar(factg0 age) ///
    a0(0) a1(1) m(7.6) yreg(linear) mreg(linear) full

* --- Optional: full 4-way decomposition (VanderWeele) via med4way ---
* med4way factg treat hads_dep factg0 age, a0(0) a1(1) m(7.6) ///
*     yreg(linear) mreg(linear) c(69.1 65.1) bootstrap reps(1000) seed(4071)
