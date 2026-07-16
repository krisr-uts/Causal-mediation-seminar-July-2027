## Causal mediation — early palliative care -> HADS depression -> FACT-G QoL
## Regression-based (VanderWeele) natural-effects estimator, delta-method CIs
# install.packages("regmedint")
library(regmedint)

d <- read.csv("palliative_mediation.csv")

fit <- regmedint(
  data      = d,
  yvar      = "factg",        # outcome:  FACT-G quality of life (continuous)
  avar      = "treat",        # exposure: early palliative care (1) vs standard (0)
  mvar      = "hads_dep",     # mediator: HADS depression (continuous)
  cvar      = c("factg0","age"),   # baseline confounders of M–Y
  a0 = 0, a1 = 1,             # contrast: treated vs control
  m_cde     = median(d$hads_dep),          # mediator level for the CDE
  c_cond    = c(mean(d$factg0), mean(d$age)), # covariate values effects are conditioned on
  mreg      = "linear",
  yreg      = "linear",
  interaction = FALSE,        # A×M interaction tested separately, negligible (p=0.81)
  casecontrol = FALSE
)
summary(fit)
