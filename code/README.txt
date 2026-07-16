Causal mediation worked example — reproducible analysis
=======================================================
Running example: early palliative care (treat) -> HADS depression (hads_dep)
                 -> FACT-G quality of life (factg), adjusting baseline QoL + age.
Simulated, n = 400.  All scripts read the one shared dataset palliative_mediation.csv.

Files
  palliative_mediation.csv   the canonical dataset (both R and Stata read this)
  analysis_R.R               regmedint (install.packages("regmedint"))
  analysis_stata.do          paramed  (ssc install paramed) + med4way alt
  simulate_and_analyse.py    how the data + estimates were generated (numpy/scipy)
  expected_output.txt        the formatted R + Stata output shown on the slides

Headline result (should reproduce exactly):
  Total effect  +5.29 (95% CI 3.90, 6.69)
  NDE (direct)  +2.87 (1.55, 4.19)
  NIE (indirect, via depression) +2.43 (1.63, 3.22)
  Proportion mediated 0.46 ;  A x M interaction negligible (p = 0.81)
