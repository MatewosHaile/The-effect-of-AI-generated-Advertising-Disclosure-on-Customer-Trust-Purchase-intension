# Analysis Methodology

**Project:** *The Effect of AI-Generated Advertising Disclosure on Consumer Trust and Purchase Intention: An Experimental Study in Addis Ababa, Ethiopia*  
**Scripts:** `Analysis/Scripts/01_data_cleaning.py` through `04_statistical_tests.py`

---

## 1. Research Design & Alignment with Objectives
The study employs a **two-group between-subjects comparison** comparing:
- **Control Group (`Non_Disclosed`, $n = 36$ AA residents; $n = 38$ total):** Viewed three product advertisements (crunchy snack, Olay Super Cream SPF 30 sunscreen, wireless ear-buds) without AI disclosure.
- **Experimental Group (`AI_Disclosed`, $n = 24$ AA residents; $n = 28$ total):** Viewed the identical advertisements accompanied by an explicit disclosure that AI was used in creating the advertisements.

### Verification of Random Assignment
Although the research proposal (`Proposal/Section 2 Research Proposal.pdf`, Section 5.1) planned random assignment of participants to the two groups, inspection of the administered questionnaire instruments (`Instruments/RESEARCH QUESTIONARIE.pdf`) and collected response files (`docs/non-disclosed`, `docs/ai disclosed`) reveals that data were collected via **two separate Google Forms** with unequal group sizes ($n = 36$ vs. $n = 24$ AA residents) and **no documented randomization protocol, allocation log, or random assignment mechanism**. Because true random assignment is not documented, the study is treated as a quasi-experimental / non-randomized two-group comparison, and findings are interpreted as **observed group differences and associations rather than proven causal effects**.

### Mapping to Research Questions & Objectives
- **RQ1 / Specific Objectives 1 & 2:** Compare consumer trust (`Ad_Trustworthiness_Num`) and purchase intention (`Purchase_Intention_Num`)—plus secondary outcomes (`Recommend_Intention_Num`, `Ad_Attractiveness_Num`, `Ad_Realism_Num`, `Product_Clarity_Num`)—between the Control and Experimental groups.
- **RQ2 / Specific Objective 3 (Product-Type Differences):** *Cannot be tested from the collected dataset.* Although the questionnaire presented three product descriptions (snack, sunscreen, ear-buds), the Google Forms instruments recorded only aggregate ratings across the advertisements rather than separate per-product items. This structural limitation is documented transparently rather than fabricated.

---

## 2. Statistical Methods & Assumption Checks

### 2.1 Descriptive Statistics
- **Categorical & Ordinal Items:** Frequency counts ($n$) and percentages (%) by group and overall (`Frequency_Tables.xlsx`).
- **Numeric / Likert Items:** Mean, Standard Deviation (SD), Median, Interquartile Range (IQR), Minimum, Maximum, Skewness, and Kurtosis (`Descriptive_Statistics.xlsx`).

### 2.2 Assumption Testing
- **Normality:** Shapiro–Wilk test conducted within each group (`Normality_and_Levene` sheet in `Statistical_Tests_Results.xlsx`). All seven numeric/Likert variables violated normality ($p < 0.05$ in both groups), which is expected for discrete 5-point ordinal scales.
- **Homogeneity of Variance:** Levene's test confirmed equal variances across all seven variables ($p > 0.06$ for all).

### 2.3 Group Comparisons
Because the outcome variables are 5-point ordinal Likert items and violate normality:
- **Primary Test:** Two-sided **Mann–Whitney $U$ test** (non-parametric, evaluating differences in rank distributions between groups), reported with rank-biserial correlation ($r$) as a non-parametric effect size.
- **Multiple Comparison Correction:** **Holm–Bonferroni** step-down adjustment applied to the **two primary outcomes** defined in the research proposal (`Ad_Trustworthiness_Num` and `Purchase_Intention_Num`, family size $m = 2$) to control the family-wise error rate ($\alpha = 0.05$). `Recommend_Intention_Num` and the post-exposure ad evaluation items (`Ad_Attractiveness_Num`, `Ad_Realism_Num`, `Product_Clarity_Num`) are treated as **secondary/exploratory outcomes** and reported with unadjusted $p$-values. Both unadjusted and Holm-adjusted $p$-values are reported.
- **Secondary / Parametric Check:** **Welch's independent-samples $t$-test** (does not assume equal variances) with **Cohen's $d$** effect size, reported alongside Mann–Whitney $U$ for completeness and alignment with the proposal.
- **Sensitivity Analysis:** All group comparisons were repeated on the full $N = 66$ sample (including the 6 non-Addis Ababa respondents) to verify robustness.

### 2.4 Correlation Analysis
- **Primary Method:** **Spearman's rank-order correlation ($\rho$)**, appropriate for ordinal Likert-scale variables and non-normal distributions.
- **Secondary Check:** **Pearson's $r$** computed for comparison.
- Evaluated across the overall Addis Ababa sample ($N = 60$), separately within Control ($n = 36$) and Experimental ($n = 24$) subgroups, and as **partial Spearman correlations** controlling for experimental condition (`Group_Code`, $df = 57$). Specifically, variables $X$ and $Y$ are rank-transformed (`scipy.stats.rankdata`), each rank vector is regressed via OLS (with intercept) on `Group_Code` to obtain group-centered rank residuals, and Pearson's $r$ is computed on the residuals with exact $t = r \sqrt{(N - 3)/(1 - r^2)}$ ($df = N - 3 = 57$).

### 2.5 Reliability Analysis
- **Cronbach's Alpha ($\alpha$)** calculated for grouped multi-item sets (*Ad Perception*, *Trust & Behavioral Intentions*, *Behavioral Intention Subscale*, and the *Combined 6-item set*).
- **Important Methodological Caveat:** Internal consistency ($\alpha$) measures inter-item correlation and **does not establish construct validity** or unidimensionality. The combined 6-item set is not presented as a validated psychometric instrument; rather, each item represents a conceptually distinct construct (visual attractiveness, perceived realism, post-exposure product clarity, advertisement trustworthiness, purchase intention, and word-of-mouth recommendation intention).
- Demographic, frequency, and group-specific categorical items were excluded from Cronbach's $\alpha$ because they do not measure a single latent construct.

### 2.6 Categorical & Subgroup Tests
- **Pearson's Chi-square ($\chi^2$) test:** Used to check baseline gender balance across groups and to test group differences in the proportion of respondents expressing positive trust (`Agree`/`Strongly agree`) and positive purchase intention (`Agree`/`Strongly agree`).
- **Kruskal–Wallis $H$ test:** Used within the Experimental group ($n = 24$) to test whether `Ad_Trustworthiness_Num` and `Purchase_Intention_Num` differed across self-reported `AI_Disclosure_Trust_Impact` categories.
- **Age Group Comparison Not Performed:** Because 57 of 60 Addis Ababa respondents (`95.0%`) belonged to the `18-24 years old` bracket and only 3 (`5.0%`) belonged to `24-30 years old`, statistical testing across age groups is underpowered and was omitted.
