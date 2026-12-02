# Statistics log

Running record of the statistical work in `data/data_processed/stats_analysis.ipynb`.
Entries are appended in order and never rewritten.

## Freeze before Step 8 (first time z meets the outcomes)

- **Timestamp:** 2026-11-15T18:42:15+00:00
- **Written:** before any Step 8 / Section 2 code existed in the notebook. Sections 0-1 had just been re-run and all integrity asserts passed.

| Item | What was hashed | SHA-256 |
|---|---|---|
| (a) Fixed-decisions cell, Section 0 (cell id `623edd16`, 1,099 characters) | The cell's source text, lines joined as stored in the .ipynb, encoded UTF-8 | `f01c950762a55edb45e86b088972c8194ed4ecc455b1cba96105efc96b86c434` |
| (b) Master table `data/data_processed/master_table_v3_240_units.csv` (25,051 bytes) | The raw file bytes | `6a07b2dd0439852dab07978ca69989c939bdf7275d85435f92a9aadc37f72688` |

**How to re-check.** (a) Take the one code cell containing both `MARGIN_PP` and `N_BOOT`, join its `source` lines, SHA-256 the UTF-8 bytes. (b) SHA-256 the CSV file as is.
Any later difference means a fixed decision or the data changed after z met the outcomes, and must be reported as a deviation with its reason.

**Note on cell (a).** The cell also holds the `MASTER_PATH` lookup (made path-robust on 2026-11-15, before this freeze). The numeric decisions in it (margin 1.0 pp, alpha 0.05, 9,999 draws, seed 42, years 2019/2020/2022, factor 2.8) are as written in Guide v3, Section 7.

## Section 2 = Guide Step 8 (descriptives), built 2026-11-15

**Contents (cells `s2a00001`-`s2a00011`).** 2a outcome-only summary (shock, recovery, net; n = 234). 2b z_so summary and histogram, groups by zero line (111 excess, 123 deficit). 2c group averages, raw (n = 234) and within-country (229 regions, 22 countries), side by side with n and an "excess minus deficit" gap row. 2d Spearman z_so vs z_github. Closing "what this is and is not" cell. Roadmap table updated (Section 2 done, Section 3 next).

**Descriptive only.** No regression, no p-value, no test, no interval, no extra grouping or subset. The within-country restriction (countries with 2+ regions) is the one stated sample change, per Guide Section 6 and Section 5 row 14.

**Replication checks (all passed, asserts in the notebook).** Sections 0-1 integrity asserts pass. Spearman z_so vs z_github = 0.785, N = 228 (Guide: about 0.78, 228). Correlation shock vs recovery = -0.31 (Guide: about -0.31). Within-country SD of shock = 1.12 pp (Guide: about 1.1 pp).

**Freeze re-check after Section 2 was built and run.** Fixed-decisions cell SHA-256 and master table SHA-256 are both identical to the values logged above. No fixed decision was changed.

**Review.**
- code-checker: recomputed every number from the CSV with fresh code, no mismatches, no bugs. Two display fixes applied (z mean shown as -0.0; counts shown as floats).
- plan-validator: all required items present, nothing extra. Wording fixes applied: the scope sentence now names the 229-region within-country sample; the Spearman wording and a "reader can see how much country differences matter" line no longer suggest a reading; the Guide's expected 0.78 was removed from the markdown (it stays in the code check); the two outcome-only orientation numbers are now mentioned in 2a; a z of exactly 0 is now asserted absent (none exists).
- Not applied (optional): an in-notebook hash re-check. The freeze is re-checked by hand as described above.

**Process note.** The agents named activity-logger, plan-validator and code-checker did not exist in this environment. The two reviews were run by general-purpose agents given those roles (read-only). The log entries were written by the main session. Only the main session edited the notebook.

**Status.** Notebook executed in place; all code cells run without error. Waiting for instruction before Section 3 (Step 9).

### Addendum to the Section 2 entry (2026-11-15, 18:54)

- Requested re-do of Section 2 found it already in the notebook on disk (24 cells, ends with "End of Part 2"); the editor tab was a stale view of the Part 1 version. No other copy of `stats_analysis.ipynb` exists in the project tree. Nothing was rewritten or duplicated.
- Freeze re-check: fixed-decisions cell and master table SHA-256 still match the values logged above.
- Change made: comments added to the non-obvious lines of the four Section 2 code cells (`s2a00003`, `s2a00005`, `s2a00007`, `s2a00009`). Parsed code (AST) is identical before and after, so the earlier code-checker and plan-validator findings still apply and the reviewers were not re-run.
- Notebook re-executed in place from the terminal (`python -m jupyter nbconvert --to notebook --execute --inplace stats_analysis.ipynb`; the bare `jupyter` command is not on the PATH). 24 cells, 10 code, 14 markdown, no error outputs, every code cell executed.
- Known and left alone: Part 1 code cell `c1f6e788` (missing-values check) follows another code cell with no markdown cell in between. It is outside Section 2.

## Step 9 - models fixed before running

Timestamp: 2026-11-15T19:09:12+00:00

This is written BEFORE any regression is run; it is the first time z_so is regressed on the outcomes. Nothing in the models below changes after the results are seen (any later change is reported as a deviation with a reason).

- **Sample:** the 234 regions that have z_so (the model sample). Country effects = one dummy per country. z_so is used as the continuous score (not the excess/deficit groups).
- **Method:** ordinary least squares (OLS), outcomes in percentage points. Point estimates only in this step; standard errors, p-values, intervals, bootstrap, Holm correction and the 1 pp margin come in Steps 10-12. The net change is not run. No other specifications.

The three models:

```
Shock       : shock    = country_effect + beta*z_so + g1*ln_pop + g2*ln_gdp + error            (H1a)
Recovery A  : recovery = country_effect + beta*z_so + g1*ln_pop + g2*ln_gdp + error            (H1b, PRIMARY)
Recovery B  : recovery = country_effect + beta*z_so + d*shock + g1*ln_pop + g2*ln_gdp + error  (SECONDARY)
```

- beta = the change in the employment-rate change, in percentage points, linked to +1 SD of z_so.
- **Expected before running:** 22 countries with 2+ regions; 229 regions effectively used (the 5 single-region countries CY, EE, LU, LV, MT add no information).
- **Freeze check done just before this entry:** the fixed-decisions cell and the master table still match the SHA-256 values logged earlier in this file.

## Section 3 = Guide Step 9 (main regressions, point estimates only)

Timestamp: 2026-11-15T19:12+00:00 (system clock at time of writing)

**What was done.** Three regressions were fitted exactly as written in the entry "Step 9 - models fixed before running" above: same formulas, same sample of 234 regions, one baseline per country, z_so as a continuous score. Only point estimates were computed. No standard errors, p-values, intervals, bootstrap, Holm correction or 1 pp margin yet (those are Steps 10-12). Net change not run. No other specifications.

**Counts.** 234 regions; 22 countries with 2+ regions; 229 regions in those countries (CY, EE, LU, LV, MT have one region each and add no information).

**Results** (beta = change in the employment-rate change, in percentage points, per 1 SD of z_so; rounded to 4 decimals as shown in the notebook):

| Model | Outcome | beta (pp per 1 SD) | within-R2 |
|---|---|---|---|
| Shock | shock | 0.0295 | 0.0196 |
| Recovery A (primary) | recovery | 0.0478 | 0.0247 |
| Recovery B (secondary) | recovery | 0.0664 | 0.2107 |

**Controls** (g1 = ln_pop, g2 = ln_gdp, d = shock control, model B only):

| Model | g1 | g2 | d |
|---|---|---|---|
| Shock | -0.0265 | -0.6256 | - |
| Recovery A | 0.2527 | 0.4725 | - |
| Recovery B | 0.2360 | 0.0784 | -0.6299 |

**Self-checks (all passed).**
- The table of numbers has full rank: 30 of 30 columns for Shock and Recovery A, 31 of 31 for Recovery B.
- Fitting with country dummies and fitting after subtracting country means give the same coefficients (largest gap 7.0e-15).
- Dropping the 5 single-region countries leaves all coefficients unchanged (largest gap 1.5e-14).
- Limit: these checks confirm the arithmetic only.

**Freeze check.** The fixed-decisions cell and the master table still match the SHA-256 values logged at the freeze (f01c950762a55edb45e86b088972c8194ed4ecc455b1cba96105efc96b86c434 and 6a07b2dd0439852dab07978ca69989c939bdf7275d85435f92a9aadc37f72688).

**Review.**
- code-checker: re-estimated all three models in a separate script, without using the notebook's code (country-dummy least squares and the country-demeaned version, plus the 229-region version). Coefficients, within-R2 and counts matched the notebook; largest difference 1.5e-14 (limit was 1e-8).
- plan-validator: found no must-fix items.
- Applied: three wording fixes in Section 3 ("first regression" instead of "first time set against the outcomes"; the country baselines remove only what affects all regions of a country equally; the self-checks show the routes agree, not that the models are right), two comments added, and one extra check that the 229-region refit is also full rank. One sentence in Section 2 that wrongly said Section 3 judges noise was corrected to say Section 4 (Steps 10-12).

**Housekeeping done first.** A one-line explanation cell was added before the missing-values check in Part 1 (no code change). The three agent role files were created in the project's .claude/agents folder (they load in the next session, so this session ran the three roles through general-purpose agents).

**Status.** Notebook executed in place with no error outputs; 35 cells. Waiting for instruction before Section 4 (Step 10).

## Step 10 - method fixed before running

Timestamp: 2026-11-15T19:25:21+00:00 (system clock at time of writing)

This entry was written BEFORE any bootstrap was run on the real outcomes; the sources are Group Guide v3 Sections 5, 7 and 8 (Step 10). Nothing below changes after the results are seen (a later change is reported as a deviation with a reason).

Items marked [impl] are implementation details that the Guide does not state.

**Checks done just before this entry.** The freeze check passed: the fixed-decisions cell and the master table match the SHA-256 values logged earlier. The Section 3 estimates in the notebook are unchanged (beta: Shock 0.0295, Recovery A 0.0478, Recovery B 0.0664).

**Specification (copied exactly):**

```
SPECIFICATION
Models: the three Step 9 models (Shock = H1a; Recovery A = H1b, primary; Recovery B = secondary). Same sample.
Clusters: the 22 countries with 2+ regions. Bootstrap sample = the 229 regions in those countries. The 5 single-region countries (CY, EE, LU, LV, MT) are excluded from the bootstrap because after country effects they have zero residual variation; assert that beta is unchanged vs Step 9 (to 1e-10).
Test of H0: beta = 0, two-sided, level 5% (95% interval).
Method: wild cluster bootstrap-t, NULL IMPOSED (restricted-model residuals), Rademacher weights, 9,999 draws, seed 42:
 1. Fit the model restricted to beta = beta0 (for p-values beta0 = 0): regress (y - beta0*z) on the controls (+ shock for model B) with country effects; keep restricted fitted values and residuals.
 2. For each draw b: y*_i = fitted_i + w_{b,g(i)} * residual_i, where w is +1 or -1 by cluster (country).
 3. Refit the UNRESTRICTED model on y*, compute t*_b = (beta*_b - beta0) / SE*_b.
 4. Observed t = (beta_hat - beta0) / SE.
 5. SE everywhere (observed and bootstrap) = cluster-robust CR1 with clusters = country, identical to statsmodels OLS with country dummies and cov_type="cluster" (default small-sample correction, K counts the dummies). [impl]
 6. Two-sided symmetric p-value: p = (1 + #{b: |t*_b| >= |t_obs|}) / (B + 1), B = 9,999. [impl]
 7. [impl] Draw the weights ONCE: rng = np.random.default_rng(42); W = rng.choice([-1.0, 1.0], size=(9999, 22)); clusters ordered ALPHABETICALLY by country code; row b of W is used for draw b. Reuse the same W for all three models and for every beta0 in step 8.
 8. 95% interval by test inversion: the set of beta0 with bootstrap p > 0.05 (same null-imposed procedure at each beta0). Find the two endpoints with a grid over beta_hat +/- 6*SE then bisection to 1e-4 pp.
Holm correction across H1a (shock) and H1b (recovery A) ONLY: Holm-adjusted p for the smaller p = min(1, 2*p_min); for the larger = min(1, max(adjusted p_min, p_max)). Recovery B is secondary: report its p and interval, no Holm.
Report per model: beta, SE (CR1), bootstrap p, 95% interval, N regions, number of clusters (22). Plus Holm-adjusted p for H1a and H1b. No asymptotic (t or normal) p-values are printed anywhere.
No reading rule, no 1 pp margin and no verdict in this step. Steps 11-12 come later.
```

**Further [impl] details added by Claude (not in the specification above, fixed now, before running)**

- a. SE(CR1) correction: G/(G-1) * (N-1)/(N-K) with G = 22, N = 229 and K = number of regressors + 22 country dummies (25 for Shock and Recovery A, 26 for Recovery B). The Step 10 sample is the 229 regions.
- b. The computation is done on country-demeaned data. This gives exactly the same beta and the same cluster SE as the country-dummy regression (checked against statsmodels in the notebook, tolerance 1e-8). It is only a faster way to run the 9,999 refits.
- c. Interval search: grid of 121 equally spaced beta0 values from beta_hat - 6*SE to beta_hat + 6*SE (SE = observed CR1 SE); walk outward from beta_hat to the first grid point with p <= 0.05 on each side; bisect between the last accepted and the first rejected value until they are closer than 1e-4 pp; the reported endpoint is the last accepted value (p > 0.05). If an endpoint is not inside the grid the notebook stops.
- d. Self-check thresholds, fixed now: (i) observed SE equals the statsmodels cluster SE to 1e-8; (ii) a rerun with seed 42 gives identical p-values; (iii) |mean of t*| < 0.1 and |skew of t*| < 0.3 (the machinery was tested on simulated outcomes only, never on the real outcomes, and gave mean about 0.01 and skew within 0.07); (iv) at each endpoint 0.05 < p <= 0.052 and beta_hat lies strictly inside the interval; (v) with beta0 = beta_hat the restricted fit has the same control coefficients and residuals as the unrestricted fit, and a refit with all weights +1 returns beta_hat (to 1e-10).
- e. Beta from the 229-region fit is compared with the Step 9 beta of the 234-region fit to 1e-10 for all three models.
- f. Figure: bootstrap t* distribution (null beta0 = 0), one panel per model, observed t marked.

## Section 4 = Guide Step 10 (uncertainty: wild cluster bootstrap-t, 95% intervals, Holm)

Timestamp: 2026-11-15T19:31:15+00:00 (system clock at time of writing)

**What was done.** The method was run exactly as fixed in the entry "Step 10 - method fixed before running" (written 2026-11-15T19:25:21+00:00, before the bootstrap was run): the three Step 9 models, 229 regions in the 22 countries with 2+ regions, 9,999 draws, seed 42, the same coin flips for all models, standard errors grouped by country (CR1), two-sided bootstrap p-values, 95% intervals by test inversion, Holm across H1a and H1b only. No reading rule, no 1 pp margin and no verdict in this step (Steps 11-12).

**Results** (beta in pp per 1 SD of z_so; 4 decimals as shown in the notebook):

| Model | beta | SE | bootstrap p | 95% interval |
|---|---|---|---|---|
| Shock (H1a) | 0.0295 | 0.0999 | 0.7680 | -0.1565 to 0.2816 |
| Recovery A (H1b, primary) | 0.0478 | 0.1620 | 0.7669 | -0.2719 to 0.4472 |
| Recovery B (secondary) | 0.0664 | 0.1582 | 0.6652 | -0.2391 to 0.4615 |

Counts: 234 regions in the model, 229 in the bootstrap sample, 22 clusters.
Holm-adjusted p: H1a 1.0 (raw 0.7680); H1b 1.0 (raw 0.7669). Recovery B has no Holm adjustment.

**Self-checks (all passed).**
- (i) Our standard errors equal the statsmodels cluster-robust standard errors; largest difference 2.8e-15 (limit 1e-8).
- (ii) A rerun with seed 42 gives identical weights and identical p-values.
- (iii) The bootstrap t* values are centred and symmetric: Shock mean +0.008, sd 0.958, skew +0.035; Recovery A mean -0.012, sd 0.987, skew -0.015; Recovery B mean -0.010, sd 1.002, skew -0.022 (limits: |mean| < 0.1, |skew| < 0.3).
- (iv) At both ends of every interval the p-value is 0.0501 (the smallest value above 0.05 that 9,999 draws can give, because p moves in steps of 0.0001), and each beta-hat lies inside its interval.
- (v) With beta0 = beta-hat the restricted fit reproduces the unrestricted fit and refitting returns beta-hat.
- Also, the beta from the 229 regions equals the Step 9 beta to 1e-10 for all three models.

**Review.** The code-checker re-wrote the whole bootstrap in a separate script without using the notebook's code (explicit country-dummy matrices, explicit cluster standard error, 9,999 separate refits, the same coin-flip construction). Everything matched: beta 5.0e-13, standard error 6.8e-14, observed t 3.0e-12, the three p-values exactly, interval ends 6.7e-13, Holm values exactly, first row of weights and cluster order identical (limits were 1e-8, 1e-12 and 1e-3). The plan-validator found no must-fix items. Applied: four wording fixes (t* and observed t now written with beta0; the "first check" pointer; "may be too optimistic"; the N columns explained and renamed "N regions (Step 9)" and "N regions (bootstrap sample)"), a neutral rewording of one bullet in "What this section is and is not", wording notes on the Holm text, the interval ("the stretch around beta-hat") and the deviation sentence, three extra comments, and a one-line guard in the interval search that stops the notebook if the accepted values on the grid are not one single stretch (on this data each grid has exactly one stretch, so nothing changed).

**Deviations from the pre-run entry:** none. The only code added after the first run is the guard above; all numbers were identical on the re-run.

**Freeze check.** The fixed-decisions cell and the master table still match the SHA-256 values logged at the freeze (f01c950762a55edb45e86b088972c8194ed4ecc455b1cba96105efc96b86c434 and 6a07b2dd0439852dab07978ca69989c939bdf7275d85435f92a9aadc37f72688).

**Process note.** The three agent role files exist in .claude/agents but are not available as sub-agent types in this session (the call returned "not found"), so general-purpose agents ran the roles again.

**Status.** Notebook executed in place, 49 cells, no error outputs, modified 2026-11-15T19:30:42+00:00. Waiting for instruction before Section 5 (Step 11).

## Step 11 - method fixed before running

Timestamp: 2026-11-15T19:47:38+00:00 (system clock at time of writing)

This entry was written BEFORE anything for Step 11 was computed; the source is Group Guide v3 Section 8, Step 11. Nothing below changes after the results are seen (a later change would be reported as a deviation, with a reason).

Items marked [impl] are implementation details that the Guide does not state.

**Checks just before this entry.** The fixed-decisions cell and the master table were checked and match the SHA-256 values logged earlier. The Section 4 results in the notebook are unchanged (SE 0.0999 for Shock and 0.1620 for Recovery A; bootstrap p 0.7680 and 0.7669).

**SPECIFICATION**
- Models: Shock (H1a) and Recovery A (H1b, primary) ONLY. Not Recovery B.
- Margin m = 1 pp (read from the Section 0 constant, not retyped).
- SE(beta) = the cluster-robust CR1 standard error from Step 10 (the stored value is reused, not re-estimated).
- Smallest detectable effect (SDE) = factor x SE(beta), 80% power, two-sided 5% test.
- The Guide gives factor 2.8 (normal approximation) and says it is nearer 2.9 with about 22 clusters, and that we must state which one we use. [impl] Decision: the HEADLINE factor is the t-based one with G-1 = 21 degrees of freedom: factor = t_{0.975, 21} + t_{0.80, 21} (about 2.94, computed with scipy, not typed). The Guide's 2.8 is also reported as a side column. Both are shown; the headline is the t-based one.
- Report per model: beta, SE, SDE (headline), SDE (2.8), margin m, margin in SE units (= m / SE), and the statement "smaller than the margin: effects of size m could be detected" or "larger than the margin: effects of size m cannot be ruled out". The reading rule is NOT applied and no verdict about H1 is written here (that is Step 12).
- The markdown notes that SDE assumes the true SE equals the estimated one, and that with about 22 clusters the SE itself is uncertain (a stated limitation).

**Further [impl] details added by Claude (fixed now, before running)**
- a. Degrees of freedom = G - 1 with G = 22 clusters (the Step 10 clusters). The 5% level is the Section 0 constant ALPHA (two-sided, so t_{0.975}); power 0.80 is a constant defined in Section 5. The Guide's 2.8 is the Section 0 constant SD_FACTOR.
- b. beta and SE are the stored Step 10 values (not re-estimated); m is the Section 0 constant MARGIN_PP.
- c. Statement rule: if the headline SDE is smaller than m the first sentence is used, otherwise the second sentence.
- d. The normal-approximation factor (z_{0.975} + z_{0.80}) is printed for reference only.
- e. Chart: for the two models, |beta|, SDE with factor 2.8 and the headline SDE as bars, with the margin m as a dashed line.
- f. Self-checks: (i) stored SEs equal the Step 10 table values; (ii) SDE equals factor x SE to 1e-12; (iii) the t-based factor lies between 2.8 and 3.0; (iv) the margin used equals the Section 0 constant.

## Section 5 = Guide Step 11 (smallest detectable effect)

Timestamp: 2026-11-15T19:51:40+00:00 (system clock at time of writing)

**What was done.** The method was followed exactly as fixed in the entry "Step 11 - method fixed before running" (written 2026-11-15T19:47:38+00:00, before anything for Step 11 was computed).
- Only Shock (H1a) and Recovery A (H1b, primary).
- Smallest detectable effect (SDE) = factor x SE, 80% power, two-sided 5% test.
- Headline factor = t(0.975, 21 df) + t(0.80, 21 df). The Guide's 2.8 is shown as a side column.
- SE = the stored Step 10 CR1 standard error. The margin m = 1 pp is read from the Section 0 constant.
- No reading rule and no verdict here (that is Step 12).

**Factors.** t-based (headline) 2.9387; Guide 2.8; normal approximation 2.8016 (reference only).

**Results** (pp per 1 SD of z_so):

| Model | beta | SE | SDE (t-based, headline) | SDE (2.8) | margin m | m in SE units | statement |
|---|---|---|---|---|---|---|---|
| Shock (H1a) | 0.0295 | 0.0999 | 0.2936 | 0.2798 | 1.0 | 10.01 | smaller than the margin: effects of size m could be detected |
| Recovery A (H1b) | 0.0478 | 0.1620 | 0.4761 | 0.4536 | 1.0 | 6.17 | smaller than the margin: effects of size m could be detected |

**Limitation stated in the notebook.** The SDE treats the estimated SE as the true SE, and with about 22 clusters the SE itself is uncertain.

**Self-checks (all passed).**
- (i) SE and beta equal the Step 10 table values.
- (ii) SDE = factor x SE to 1e-12.
- (iii) The t-based factor is between 2.8 and 3.0, is built from 21 degrees of freedom (22 clusters - 1) and equals t(0.975, 21) + t(0.80, 21) to 1e-12.
- (iv) The margin used is the Section 0 constant. Note: check (iv) cannot fail by construction (the column is filled from the constant); it documents that m was not retyped.

**Review.** The code-checker recomputed the factor and the SDEs in a separate script without the notebook's code, taking the SE from its own statsmodels cluster-robust fit. All values matched, largest difference 3.6e-14 (limit 1e-10); the statements follow the rule. The plan-validator found one must-fix (the long statement column was cut off in the printed table; fixed by showing the full text) and several wording points, all applied:
- the section intro no longer speaks of what a null result would show;
- the microphone analogy was made accurate (the SDE is the quietest voice clearly picked up 8 times in 10);
- the factor text now says both terms are in SE units and what 80% power means;
- two sentences in "What this section is and is not" were corrected (the SDE is computed from the SE alone; the reading rule is only mentioned as Step 12);
- the 2.8-3.0 range is described as a sanity range.
Extra asserts added: G = 22 and 21 degrees of freedom, factor recomputed from t(0.975, 21) + t(0.80, 21), and the chart labels must match the table rows.

**Deviations from the pre-run entry:** none. All numbers were identical before and after the fixes.

**Freeze check.** The fixed-decisions cell and the master table still match the SHA-256 values logged at the freeze (f01c950762a55edb45e86b088972c8194ed4ecc455b1cba96105efc96b86c434 and 6a07b2dd0439852dab07978ca69989c939bdf7275d85435f92a9aadc37f72688). Section 4 results unchanged.

**Process note.** The three agent role files exist in .claude/agents but are still not available as sub-agent types in this session, so general-purpose agents ran the roles.

**Status.** Notebook executed in place, 59 cells, no error outputs, modified 2026-11-15T19:51:14+00:00. Waiting for instruction before Section 6 (Step 12, reading the answer).


## Step 12 - reading rule fixed before applying

Timestamp: 2026-11-15T19:58:08+00:00

This entry was written BEFORE the reading rule was applied to the stored results. The sources are Group Guide v3 Section 7 (reading rule), Section 8 Steps 11-12 and Section 9 (limitations). The rule is applied mechanically and does not change after the result is seen. A later change would be reported as a deviation, with a reason.

Items marked [impl] are the user's reading of how the Guide's rules combine (this is not stated in the Guide). The block "Further [impl] details added by Claude" below was also fixed now, before applying.

To be plain about timing: the Step 10 and Step 11 results were already stored in the notebook and known when these combination details were fixed. The Guide's own reading rule was fixed on 13 November 2026, before any result was seen.

Just before this entry, the fixed-decisions cell and the master table were checked. They match the SHA-256 values logged earlier. The saved results of Sections 3-5 in the notebook are unchanged.

```
THE RULE (applied mechanically; no judgement, no change after seeing the result)
Inputs: stored results from Sections 4-5 (no number is retyped): for H1a (shock) and H1b (recovery A): beta, bootstrap p, 95% interval, SDE; margin m (Section 0 constant); alpha 0.05.
Holm across the two: smaller p significant if p_min < 0.025; then the larger p significant if p_max < 0.05.
Positive estimate = smaller drop (H1a) or stronger recovery (H1b).
Outcomes, evaluated in this order [impl precedence]:
 1. Any hypothesis significant after Holm:
    - at least one significant with a positive estimate and none significant with a negative one -> "H1 supported";
    - significant negative estimate and none significant positive -> "Evidence against H1 (excess regions did worse)";
    - significant results of opposite signs, or one significant with the other estimate of opposite sign and the other not significant -> "Mixed result" [impl: "significant" always means after Holm].
 2. Otherwise, if BOTH 95% intervals lie strictly inside (-m, +m) AND both SDEs are smaller than m [impl: Step 11 says a null with SDE > m is inconclusive] -> "No meaningful difference".
 3. Otherwise -> "Inconclusive".
Recovery B is a CHECK only: it never changes the verdict. Report whether B points the same way (sign, interval inside +/- m).
```

**Further [impl] details added by Claude (fixed now, before applying)**

a. Inside item 1 the order of the checks is: Mixed first (the two estimates have opposite signs and at least one is significant after Holm), then "H1 supported" (at least one significant with a positive estimate), then "Evidence against H1" (at least one significant with a negative estimate). Reason: the Guide allows both "supported" and "mixed" when one result is significant and positive and the other estimate is negative but not significant; the user's third bullet names that case as Mixed, and it would never be reached if "supported" were tested first.
b. Significance after Holm is computed from the stored bootstrap p-values: smaller p significant if p_min < 0.025 (alpha/2); the larger p significant only if the smaller one is significant and p_max < 0.05 (alpha). Strict inequalities. If the two p-values are equal, H1a counts as the smaller.
c. "Positive" means beta > 0, "negative" means beta < 0; a beta of exactly 0 is neither and is never "opposite".
d. Item 2 uses strict inequalities: -m < lower limit and upper limit < +m, and SDE < m, where SDE is the headline t-based SDE of Step 11.
e. Labels are exactly: "H1 supported"; "Evidence against H1 (excess regions did worse)"; "Mixed result"; "No meaningful difference"; "Inconclusive".
f. Recovery B check reports: whether its estimate has the same sign as Recovery A, whether its 95% interval lies strictly inside (-m, +m), and its own bootstrap p (no Holm). It never changes the verdict.
g. The function that applies the rule is tested on synthetic inputs before it is used on the real results: supported; against; mixed (two significant, opposite signs); mixed (one significant, other estimate opposite and not significant); no meaningful difference; inconclusive (wide interval); inconclusive (SDE larger than m); significant but inside the margin (rule 1 takes precedence over rule 2); Holm blocks two uncorrected p-values of 0.03 and 0.04; a smaller p of exactly 0.025 is not significant.
h. The verdict is checked against a second, independently written application of the rule that uses the stored Holm-adjusted p-values (adjusted p < 0.05) instead of the raw thresholds.
i. Numbers in sentences are built from stored variables (no number typed in text). Wording: "associated with", never "caused"; the margin was fixed in advance; the result is about Stack Overflow activity in 2019 as a proxy for programming capacity.
j. Limitations text: the "Short version for the paper" paragraph of Guide Section 9 is copied verbatim and marked as copied; plus a pointer list to the Guide's numbered limitations 1-21 (the Limitation column only). No new limitations are written.


## Section 6 = Guide Step 12 (reading the answer)

Timestamp: 2026-11-15T20:07:01+00:00

**What was done.** The reading rule written in the entry "Step 12 - reading rule fixed before applying" (timestamp 2026-11-15T19:58:08+00:00) was applied once, mechanically, to the stored results of Sections 4 and 5. Recovery B is a check only.

**Verdict (copied exactly).** "Under the fixed reading rule the answer is: No meaningful difference (shock: beta = 0.0295 pp per 1 SD, 95% interval -0.1565 to 0.2816, bootstrap p = 0.7680; recovery A: beta = 0.0478 pp per 1 SD, 95% interval -0.2719 to 0.4472, bootstrap p = 0.7669; margin m = 1 pp)."

**Why (the rule's own conditions, as the notebook states them).**
- Neither test is significant after Holm (Holm-adjusted p: H1a 1.0, H1b 1.0).
- Both 95% intervals lie strictly inside -1 to +1 pp.
- Both smallest detectable effects are smaller than the margin (Shock 0.2936 pp, Recovery A 0.4761 pp).

**Table** (pp per 1 SD of z_so, 4 decimals)

| Model | role | beta | SE | bootstrap p | 95% interval | Holm-adjusted p | SDE |
|---|---|---|---|---|---|---|---|
| Shock | H1a, primary | 0.0295 | 0.0999 | 0.7680 | -0.1565 to 0.2816 | 1.0 | 0.2936 |
| Recovery A | H1b, primary | 0.0478 | 0.1620 | 0.7669 | -0.2719 to 0.4472 | 1.0 | 0.4761 |
| Recovery B | check only | 0.0664 | 0.1582 | 0.6652 | -0.2391 to 0.4615 | not applied | not applied |

Regions: 234 in the model, 229 used by the bootstrap; 22 clusters.

**Recovery B check (not used for the verdict).** Same sign as Recovery A; its 95% interval lies strictly inside -1 to +1 pp.

**Tests of the rule on made-up inputs.** 11 cases, every branch returns the expected label (the 10 cases listed in the pre-run entry plus one extra: "supported: only the smaller p is significant"). Self-checks passed: rule inputs equal the Section 4 and 5 tables; the verdict equals an independent re-application of the rule (also on all 11 test cases); the plot was drawn from the stored intervals.

**Review.** The code-checker re-applied the rule in a separate script without the notebook's code to the full-precision stored numbers: same label, same flags; it also compared the rule with a second, differently structured implementation on 40,000 random cases with no disagreement, and all five labels occurred. No must-fix. The plan-validator checked the section against the Guide and against the log and found no must-fix item, and listed no new deviation from the plan in Sections 0-6. Applied after review: the scope sentence in the section header was corrected (the only typed numbers are the made-up test numbers; results come from Sections 4 and 5); one sentence was added saying that two details of how the rule combines (the SDE condition and the order of the checks inside item 1) were fixed in the log after the Section 4-5 results were stored but before the rule was applied; the function and its tests were split into two cells; check (ii) was reworded and now also confirms the recomputed Holm-adjusted p-values equal the stored ones; the plot check now reads the intervals back from the drawn figure; small extra asserts (label order, a reason is always given for "Inconclusive").

**Limitations.** The notebook copies the Guide's Section 9 "Short version for the paper" verbatim and lists the Guide's 21 numbered limitations as pointers; no new limitation was written.

**Deviations from the plan.** None. (Logged earlier and not new: the one-line guard added to the Step 10 interval search; the within-R2 column in Step 9.)

**Freeze check.** The fixed-decisions cell and the master table still match the SHA-256 values logged at the freeze (f01c950762a55edb45e86b088972c8194ed4ecc455b1cba96105efc96b86c434 and 6a07b2dd0439852dab07978ca69989c939bdf7275d85435f92a9aadc37f72688).

**Status.** Notebook executed in place, 76 cells, no error outputs, modified 2026-11-15T20:06:06+00:00. This is the last analysis step of the plan.


## Summary for group mates

Timestamp: 2026-11-15T20:07:02+00:00

- Decided before seeing results: freeze marker 2026-11-15T18:42:15+00:00 (fixed decisions cell and master table fingerprints); models fixed 2026-11-15T19:09:12+00:00 (Step 9); bootstrap method 2026-11-15T19:25:21+00:00 (Step 10); detectable-effect method 2026-11-15T19:47:38+00:00 (Step 11); reading rule combination details 2026-11-15T19:58:08+00:00 (Step 12). The Guide's own reading rule was fixed on 13 November 2026 before any result; the Step 12 combination details were logged after the Step 10-11 results were stored but before the rule was applied.
- What was run (all in stats_analysis.ipynb): Step 8 descriptives; Step 9 three regressions with country effects (234 regions); Step 10 wild cluster bootstrap with 22 country clusters, 9,999 draws, seed 42, 95% intervals and Holm; Step 11 smallest detectable effect; Step 12 the reading rule.
- Verdict: No meaningful difference.
- The numbers: Shock beta 0.0295 pp per 1 SD (95% interval -0.1565 to 0.2816, bootstrap p 0.7680); Recovery A beta 0.0478 (-0.2719 to 0.4472, p 0.7669); Holm-adjusted p 1.0 for both; smallest detectable effects 0.2936 and 0.4761 pp; margin 1 pp; Recovery B points the same way.
- What it means: an association, not a cause, for Stack Overflow activity in 2019 as a proxy for programming capacity. The 95% intervals do not reach the 1 pp margin. It does not show that there is no relationship of any size.
- Main limitations (Guide Section 9): Stack Overflow is a proxy and only about 61% of EU-located users could be placed in a region; about 22 countries carry the answer; the employment rate does not capture hours and some series have breaks; the result is an association, not a cause.
- Deviations from the plan: none.
- Still open: Moughit's activity-count script and its README; documenting how deleted-account users get a location. Nothing was rebuilt or changed in the data here (the Guide's "rebuild the master table" item was not part of Steps 8-12).


## Readability refactor - no numerical change

Timestamp: 2026-11-15T20:41:43+00:00

**What this is.** A readability refactor of stats_analysis.ipynb after Step 12. Only structure, names and comments changed. No number, decision, threshold, seed, margin, draw count or rule was changed. A backup of the notebook as it was before the refactor (identical to the version last saved 2026-11-15T20:06:06+00:00) is in the same folder: data/data_processed/stats_analysis_before_refactor.ipynb.

**What changed.**
1. Step 9 is now written as plain formula fits, for example smf.ols("shock ~ z_so + ln_pop + ln_gdp + C(country_code)", data); the subtract-the-country-means version is kept only as a check.
2. The bootstrap engine and the check functions moved out of the main sections into one clearly marked "Helper code" block right after Part 1 (they have to be defined before the sections use them, because the notebook runs from top to bottom). Appendix A at the end explains the engine in plain words and Appendix B at the end runs every check again with its details.
3. Cryptic variable names were replaced by meaning-carrying names (a ModelFit and a BootstrapSample dataclass), with a one-line key to the old names in the helper-code header and in Appendix A.
4. Comments now say why, not what.
5. Each main section ends with a one-line cell that runs its checks and prints "All checks passed (see Appendix B)."; 18 "You can skip the code" notes were added above heavy cells.
6. read_answer stays in Section 6; its tests moved to Appendix B and still run (one line) before the rule is applied to the real results.
7. The inline data checks in Sections 1 and 2 stayed where they were.
Cells: 76 before, 89 after.

**Frozen items unchanged.** The Section 0 fixed-decisions cell is byte-identical (sha256 f01c950762a55edb45e86b088972c8194ed4ecc455b1cba96105efc96b86c434) and the master table is unchanged (sha256 6a07b2dd0439852dab07978ca69989c939bdf7275d85435f92a9aadc37f72688). The one code cell that contains both MARGIN_PP and N_BOOT is still the Section 0 cell.

**Comparison with the version before the refactor, full precision.** All stored results of Sections 2 to 6, including the 9,999 bootstrap t values of each model and a fingerprint of the coin flips: 30,142 decimal numbers compared to 1e-12, largest difference 1.153e-14 (a coefficient in Step 9, from using the statsmodels formula fit instead of the earlier least-squares route); 175 exact comparisons (counts, labels, the full verdict sentence and interpretation text, the fingerprint of the coin flips) all identical; 0 problems.

**Comparison of saved outputs.** Every cell present in both versions, and the moved check outputs against their new Appendix B versions: 462 numbers compared, 0 mismatches, counts identical, largest difference 1.4e-14 (only in the printed gap sizes of the checks).

**Checks added during the refactor (they do not change any result).** The test list of read_answer went from 11 to 12 cases (new case: the second test has the smaller p and the first estimate is exactly zero; the earlier Section 6 entry says 11). A check that the Holm helper gives the adjusted p-values to the right test. A check that the countries are in alphabetical order. A check that the bootstrap sample equals the Step 9 effective sample. The interval-end check now uses the Section 0 level ALPHA instead of a typed 0.05.

**Review.** The plan-validator found no change to any number, decision, threshold, seed, margin, draw count or rule, and judged the departures from the brief justified. The code-checker recomputed the key results in a separate script without the notebook's code (own design matrix and own bootstrap) and matched the new notebook: beta 2.8e-15, SE 6.9e-16, observed t 2.9e-14, bootstrap p-values exactly, t values 6.8e-14, interval ends 3.3e-15, SDE 2.1e-15, Holm values exactly, same Step 12 label. Applied after review: one sentence in 6b that wrongly said the tests run before the rule was corrected and made true; stale references fixed; "Setup" renamed "Helper code" because Section 0 is also called Setup; the rename key was completed; wordy comments were reduced; three more skip notes and four why-comments in Part 1 (code unchanged); one assert in the plot cell made meaningful. The reviewers were not run again after these last fixes; both comparisons above and the read-back of the file were repeated on the final notebook.

**Deviations from the brief (judged justified).** The engine and check code sit in a helper-code block near the top, not in appendices at the end, because of run order; the field that holds the demeaned regressors is called regressors_demeaned (it also holds z_so).

**Status.** Notebook executed in place from the terminal, 89 cells (31 code, 58 markdown), no error outputs, every code cell executed, modified 2026-11-15T20:40:34+00:00.

## Second readability pass (cell split) - no numerical change

Timestamp: 2026-11-15T21:11:42+00:00

**What this is.** A second readability pass on stats_analysis.ipynb, after the first one. Only the size of the code cells changed (heavy cells were cut into small cells, with a one-line plain-words markdown cell above each) and a few comments that only repeated the code were removed. No number, name, threshold, seed, formula, rule or word of the verdict was changed. A backup of the notebook as it was before this pass (identical to the version last saved 2026-11-15T20:40:34+00:00) is in the same folder: data/data_processed/stats_analysis_before_split.ipynb. The earlier backup stats_analysis_before_refactor.ipynb was not touched.

**What changed.** The 142-line bootstrap-engine cell became 10 small cells (one function or container each) and the 228-line check cell became 20 small cells. In Section 6, the cell with LABELS, read_answer and the test call (46 lines) became 3 cells, and the verdict-and-interpretation cell (65 lines) became 4 cells; the one-line call that runs the tests of the reading rule before it is applied to the real results was kept. The two long check functions (Step 9 and Step 10) could not be cut without splitting a function, so each was written as a few small named sub-functions that run in the same order and print the same lines as before. Cells: 89 before (31 code, 58 markdown), 158 after (64 code, 94 markdown). Longest code cell: 35 lines (before: 228). The five longest after the split: 35 lines (Helper code, the Step 12 check), 32 (Section 6, read_answer), 31 (Section 5), 30 (Section 4), 30 (Section 2).

**Frozen items unchanged.** The Section 0 fixed-decisions cell is byte-identical (sha256 f01c950762a55edb45e86b088972c8194ed4ecc455b1cba96105efc96b86c434), the master table is unchanged (sha256 6a07b2dd0439852dab07978ca69989c939bdf7275d85435f92a9aadc37f72688), and the Section 0 cell is still the only code cell that contains both MARGIN_PP and N_BOOT.

**Comparison with the version before this pass, full precision.** All stored results of Sections 2 to 6, including the 9,999 bootstrap t values of each model and a fingerprint of the coin flips: 30,142 decimal numbers compared to 1e-12, largest difference 0.0; 175 exact comparisons (counts, labels, the full verdict sentence and interpretation text, the coin-flip fingerprint) all identical; 0 problems.

**Comparison of every saved output in order (independent of how the outputs are spread over cells).** 473 numbers compared, largest difference between decimals 0.0, counts identical, 0 mismatches; 4 figures identical byte for byte; the text is identical (164 non-empty lines before and after; the only difference is one empty line where the verdict sentence and the paragraph now come from two cells); no error output; every code cell ran.

**Review (two rounds, on the final notebook).** The plan-validator found no change to any number, name, threshold, seed, formula or verdict text, and no must-fix item. The code-checker recomputed Steps 9, 10 and 11 and the verdict label in a separate script without the notebook's code, and everything matched (Step 9 beta and within-R2 exactly; Step 10 beta 3.5e-17, SE 2.8e-17, observed t 3.3e-16, all 9,999 t values 2.4e-15, bootstrap p-values exactly 0.768, 0.7669, 0.6652, interval ends 1.1e-16, Holm exactly; Step 11 factor exactly, SDE 5.6e-17; label "No meaningful difference"). The code of every cell outside the Section 0 cell is identical in the two versions except for the Step 9 and Step 10 check functions, which were deliberately decomposed. After the first review round only comments and markdown wording were touched (the parsed code of every cell was asserted identical) and the second round confirmed it.

**Finding to note (not changed in this pass, because this pass only cuts cells).** The code-checker corrupted the bootstrap in scratch copies and the notebook's checks caught 4 of 6 corruptions. Not caught: (a) a sign flip of the coin flips inside boot_p (this does not change the result mathematically) and (b) scrambling the coin flips at region level inside boot_p (the rerun check compares boot_p with itself). The independent recomputation matches the notebook's p-values exactly, so nothing is wrong now. An independent rebuild of the bootstrap outcomes for the first draws could be added as a new check in a later step.

**Status.** Notebook executed in place from the terminal, 158 cells, no error outputs, modified 2026-11-15T21:09:25+00:00.
