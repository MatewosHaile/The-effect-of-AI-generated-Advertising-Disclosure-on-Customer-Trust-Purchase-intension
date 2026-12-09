# Final Academic & Statistical Review Log

**Project:** *The Effect of AI-Generated Advertising Disclosure on Consumer Trust and Purchase Intention: An Experimental Study in Addis Ababa, Ethiopia*  
**Date:** December 10, 2026

---

## 1. What Was Checked
1. **Proposal & Questionnaire Alignment (`Proposal/Section 2 Research Proposal.pdf`, `Instruments/RESEARCH QUESTIONARIE.pdf`):**
   - Verified which outcomes were defined as primary vs. secondary in the proposal's General Objective, Specific Objectives 1–3, and Problem Statement.
   - Inspected both instruments and raw data (`docs/non-disclosed`, `docs/ai disclosed`) for documentation of random assignment.
   - Verified the bibliography on page 5 of the proposal against in-text citations (`Grigsby et al., 2025`; `Kučinskas & Survilaite, 2025`).
2. **Statistical Scripts & Outputs (`04_statistical_tests.py`, `Statistical_Tests_Results.xlsx`, `Correlation_Results.xlsx`, `Reliability_Results.xlsx`, `Descriptive_Statistics.xlsx`, `Frequency_Tables.xlsx`):**
   - Verified sample sizes ($N = 60$ Addis Ababa residents: $36$ Control, $24$ Experimental; $N = 66$ full sensitivity sample: $38$ Control, $28$ Experimental).
   - Verified the mathematical implementation of partial Spearman rank correlations controlling for experimental condition (`Group_Code`) against the closed-form partial Spearman formula.
   - Checked consistency of all $p$-values, effect sizes, means, SDs, and correlation coefficients across Excel workbooks, scripts, charts, and the Word report.

---

## 2. What Was Corrected
1. **Primary vs. Secondary Outcome Classification & Holm–Bonferroni Family ($m = 2$):**
   - Corrected the report and `04_statistical_tests.py` so that **Ad Trustworthiness** and **Purchase Intention** are defined as the **two primary outcomes** ($m = 2$, matching the proposal), while **Recommendation Intention** (along with Ad Attractiveness, Ad Realism, and post-exposure Product Clarity) is explicitly classified as a **secondary/exploratory outcome**.
   - Recomputed Holm–Bonferroni adjusted $p$-values for the $m = 2$ primary family in `Statistical_Tests_Results.xlsx` (`Group_Comparisons` sheet) and updated the report:
     - **Ad Trustworthiness:** MW raw $p = 0.0085 \rightarrow$ Holm $p = 0.0156$; Welch raw $p = 0.0085 \rightarrow$ Holm $p = 0.0162$.
     - **Purchase Intention:** MW raw $p = 0.0078 \rightarrow$ Holm $p = 0.0156$; Welch raw $p = 0.0081 \rightarrow$ Holm $p = 0.0162$.
     - **Recommendation Intention (Secondary):** MW raw $p = 0.0281$, Welch raw $p = 0.0166$ (unadjusted).
2. **Section 9 Statistical Results Table Structure:**
   - Replaced the ambiguous `"Effect Size / Welch Holm"` column with distinct, clearly labeled columns: `Outcome Tier`, `Ctrl vs Exp M`, `Cohen's d`, `Welch raw p-value`, `Welch Holm-adj. p`, `MW raw p-value`, and `MW Holm-adj. p`, and explicitly noted that Holm–Bonferroni correction applies to $p$-values, not Cohen's $d$.
3. **Product Clarity Interpretation:**
   - Replaced the overly strong claim that AI disclosure did not impair understanding with the statistically accurate statement: *"There was no statistically detectable difference in post-exposure product clarity between the control and experimental groups (3.47 vs. 3.46, U = 426.5, p = 0.9360). However, this result should not be interpreted as proof that the two conditions are equivalent."*
   - Ensured `Product_Clarity` is consistently described as a **post-exposure comprehension measure**, never a baseline characteristic.
4. **Statistical Interpretation & Framing:**
   - Clarified that Mann–Whitney $U$ tests evaluate differences in **rank distributions** rather than assuming identical shapes or testing medians alone.
   - Ensured non-significant findings (e.g., gender differences, product clarity, ad attractiveness/realism) are never described as proof of equivalence.
   - Added an explicit **Statistical Significance vs. Practical Importance** discussion in Section 10.
   - Maintained quasi-experimental, non-causal language throughout.
5. **References Section Added:**
   - Added a **References** section at the end of the Word report containing the full citations for `Grigsby et al. (2025)` and `Kučinskas & Survilaite (2025)` verbatim from `Proposal/Section 2 Research Proposal.pdf` (p. 5).

---

## 3. What Was Verified
- **Partial Spearman Correlation Method (`04_statistical_tests.py`):** Verified that rank-transforming $X$ and $Y$ (`scipy.stats.rankdata`), taking OLS residuals on `Group_Code` (with intercept), and computing Pearson $r$ with $t = r\sqrt{(N-3)/(1-r^2)}$ on $df = N - 3 = 57$ matches the closed-form partial Spearman formula to machine precision ($\text{diff} \le 3.33 \times 10^{-16}$):
  - Trust–Purchase: $\rho_{\text{partial}} = 0.7512$ ($p < 0.0001$)
  - Trust–Recommend: $\rho_{\text{partial}} = 0.6378$ ($p < 0.0001$)
  - Purchase–Recommend: $\rho_{\text{partial}} = 0.7655$ ($p < 0.0001$)
- **Cross-File Consistency:** Verified that sample sizes ($N = 60$ primary; $N = 66$ sensitivity), means, SDs, correlations, Cronbach's $\alpha$ ($0.7906$–$0.9040$), and $p$-values match across `Descriptive_Statistics.xlsx`, `Frequency_Tables.xlsx`, `Correlation_Results.xlsx`, `Reliability_Results.xlsx`, `Statistical_Tests_Results.xlsx`, `Analysis_Methodology.md`, and the Word report.

---

## 4. What Remains Uncertain or Requires Manual Verification
1. **File Lock on `Data_Analysis_Report.docx`:** If `Data_Analysis_Report.docx` was open in Microsoft Word during generation, the latest output was written to `Data_Analysis_Report_Updated.docx`; close Word and replace `Data_Analysis_Report.docx` (or re-run `python Analysis\Scripts\05_generate_report.py`).
2. **External Reference Verification:** `Grigsby et al. (2025)` and `Kučinskas & Survilaite (2025)` were verified against the project's own `Section 2 Research Proposal.pdf` (p. 5), but their external DOIs and publication metadata were not independently queried online.
3. **Product-Type Moderation (RQ2 / Specific Objective 3):** Cannot be answered from the collected data because per-product ratings were not collected.
4. **Random Assignment Documentation:** No randomization log or allocation mechanism is documented in the project files; causal claims remain unwarranted without further documentation from the data collection team.
