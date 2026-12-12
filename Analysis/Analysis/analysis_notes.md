# Analysis Notes

**Study:** *The Effect of AI-Generated Advertising Disclosure on Consumer Trust and Purchase Intention: An Experimental Study in Addis Ababa, Ethiopia*  
**Raw Sources (untouched):** `docs/non-disclosed` (Group A: No AI disclosure) and `docs/ai disclosed` (Group B: AI disclosure)  
**Cleaned Primary Sample:** `Data/Cleaned/cleaned_data.csv` ($N = 60$ Addis Ababa residents)

---

## 1. Data Completeness and Cleaning Summary
- **Total raw responses:** **66** (38 in Group A from `docs/non-disclosed`; 28 in Group B from `docs/ai disclosed`).
- **Missing values:** **0** missing values across all columns in both raw files.
- **Informed consent:** **66 out of 66 (100%)** agreed to participate (`"Yes i do"`).
- **Target population screening (Addis Ababa residents):** Per Section 5.1 of `proposal.pdf`, the target population is residents of Addis Ababa (planned sample ~60–100). **6 respondents** answered `"No"` to *"Do you currently live in addis ababa"* and were removed from the primary analytic sample:
  - Group A removed (2): `A_09`, `A_33`
  - Group B removed (4): `B_06`, `B_09`, `B_11`, `B_28`
  - **Final primary sample:** **$N = 60$** (Group A = 36, Group B = 24). All 66 consented rows are preserved in `All_Consented_N66` inside [cleaned_data.xlsx](file:///c:/IMPO/analysis/Data/Cleaned/cleaned_data.xlsx) for sensitivity checking.
- **Duplicate check:** 0 exact duplicates. One pair in Group A (`A_24` and `A_35`) had identical non-timestamp answers submitted 14 hours and 23 minutes apart (`2026/12/08 10:26:44 PM` and `2026/12/09 12:50:09 PM`) matching the most common answer pattern; both were kept.
- **Text standardization (no answers changed or invented):**
  - `"Attract"` $\rightarrow$ `"Attractive"` for `A_01` and `A_02` (both map to `4`).
  - `"slightly realistic"` $\rightarrow$ `"Slightly realistic"` (case normalization; both map to `2`).
  - Extra spaces in headers and text were trimmed; Group B-only items (`AI_Ad_Encounter_Freq`, `AI_Disclosure_Trust_Impact`) were left blank (`NaN`) for Group A.

---

## 2. Participant Characteristics ($N = 60$)
- **Gender:** 33 Female (55.0%) and 27 Male (45.0%). Group A had 21 Female (58.3%) and 15 Male (41.7%); Group B had 12 Female (50.0%) and 12 Male (50.0%). A Chi-square test confirmed no significant gender imbalance between groups ($\chi^2 = 0.14$, $df = 1$, $p = 0.711$).
- **Age Group:** 57 respondents (95.0%) were **18–24 years old** (33 in Group A, 24 in Group B), and 3 respondents (5.0%) were **24–30 years old** (all 3 in Group A).
- **Social Media Ad Exposure:** Overall Mean = 3.97 (SD = 0.76) on a 1–5 scale. Nearly all respondents saw social media ads `Frequently` (48.3%), `Very frequently` (25.0%), or `Sometimes` (25.0%); only 1 person (1.7%) said `Rarely`.
- **AI Ad Encounter Frequency (Group B only, $n = 24$):** 50.0% `Frequently`, 37.5% `Sometimes`, 12.5% `Very frequently`.

---

## 3. Research Question 1: Does AI Disclosure Affect Trust and Purchase Intention?

### Assumption Checks
Before choosing the group-comparison test, we checked normality and equal variances for all 5-point Likert items:
1. **Normality (Shapiro–Wilk test):** Violated in both groups for every outcome ($p \le 0.023$ in all cases; for Trust and Purchase Intention, $p \le 0.0034$). This is expected because 5-point Likert items are discrete ordinal scores.
2. **Equal Variances (Levene's test):** Satisfied for all outcomes ($p = 0.448$ to $0.935$).

**Test Choice:** Because the normality assumption is not met and the outcomes are 5-point ordinal scales, we use the **two-sided Mann–Whitney $U$ test** (with rank-biserial correlation $r$ as effect size) as the primary test, and report **Welch's independent-samples $t$-test** (with Cohen's $d$) alongside it as a parametric check. To control false positives across the two primary outcomes, we also report **Holm–Bonferroni adjusted $p$-values**.

### Main Findings (Simple English)
Participants who were told the ads were created with AI (**Group B, $n = 24$**) reported **significantly lower trust** and **significantly lower purchase intention** than participants who viewed the exact same ads without AI disclosure (**Group A, $n = 36$**):

| Outcome (1–5 Scale) | Group A Mean (SD) | Group B Mean (SD) | Difference (B − A) | Mann–Whitney $U$ ($p$) | Holm-Adjusted $p$ | Effect Size ($r$ / Cohen's $d$) | Welch's $t$ ($p$) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Consumer Trust** (Primary) | 3.44 (0.81) | 2.83 (0.87) | **−0.61** (lower in B) | $U = 267.0$ ($p = 0.0085$) | **$p = 0.0156$** | $r = -0.38$ / $d = -0.73$ | $t = -2.74$ ($p = 0.0085$) |
| **Purchase Intention** (Primary) | 3.67 (0.86) | 3.04 (0.86) | **−0.63** (lower in B) | $U = 264.5$ ($p = 0.0078$) | **$p = 0.0156$** | $r = -0.39$ / $d = -0.73$ | $t = -2.76$ ($p = 0.0081$) |
| Recommendation Intention | 3.36 (0.93) | 2.79 (0.83) | −0.57 (lower in B) | $U = 293.0$ ($p = 0.0281$) | — | $r = -0.32$ / $d = -0.64$ | $t = -2.47$ ($p = 0.0166$) |
| Ad Attractiveness | 3.44 (0.97) | 2.96 (1.04) | −0.49 (not sig.) | $U = 321.0$ ($p = 0.0822$) | — | $r = -0.26$ / $d = -0.49$ | $t = -1.82$ ($p = 0.0751$) |
| Ad Realism | 2.94 (1.01) | 2.50 (1.02) | −0.44 (not sig.) | $U = 316.0$ ($p = 0.0698$) | — | $r = -0.27$ / $d = -0.44$ | $t = -1.66$ ($p = 0.1039$) |
| Product Clarity | 3.47 (1.03) | 3.46 (1.02) | −0.01 (not sig.) | $U = 426.5$ ($p = 0.9360$) | — | $r = -0.01$ / $d = -0.01$ | $t = -0.05$ ($p = 0.9591$) |

- **What this means in plain English:** Showing an AI disclosure statement lowered average consumer trust by **0.61 points** and lowered average purchase intention by **0.63 points** on the 5-point scale. Both differences are statistically significant ($p_{\text{Holm}} = 0.0156$) with medium-to-large negative effect sizes ($|d| \approx 0.73$).
- **Non-significant findings (reported honestly):** AI disclosure did **not** have a statistically significant effect on **Ad Attractiveness** ($p = 0.082$), **Ad Realism** ($p = 0.070$), or **Product Clarity** ($p = 0.936$). Both groups understood the advertised products equally well.
- **Within Group B ($n = 24$):** 37.5% (9/24) said knowing AI was used affected their trust (`Yes it affected it`), 25.0% (6/24) said `Moderately affected`, and 37.5% (9/24) said `No it is not affected`.
- **Sensitivity Check ($N = 66$):** Including the 6 non-Addis Ababa residents gave the same conclusion: Trust ($p_{\text{Holm}} = 0.0295$) and Purchase Intention ($p_{\text{Holm}} = 0.0076$) remained significantly lower in Group B.

---

## 4. Research Question 2 & Specific Objective 3: Product-Type Differences
- **Data Status:** **Research Question 2 and Specific Objective 3 could not be tested.** Neither raw questionnaire file (`docs/non-disclosed` or `docs/ai disclosed`) contains any product-specific questions, product identifiers, or record of which product each rating refers to. Each respondent gave only one overall rating across the viewed advertisements (*"of the products"*, *"this product"*). Per study rules, no product-level results were estimated or created.
- **Measurement of Primary Outcomes (Single Items):**
  - **Consumer Trust (single item, 1–5 Likert scale):**
    - Group A (`docs/non-disclosed`): `"I consider this advertisement trustworthy "`
    - Group B (`docs/ai disclosed`): `"I consider this ai generated advertisement trustworthy "`
    - *(Group B also included a separate single-item categorical question: `"Knowing that AI was used to create the advertisement affects how much I trust the product"`.)*
  - **Purchase Intention (single item, 1–5 Likert scale):**
    - Both Group A and Group B: `"I would consider purchasing this product."`
- **How to Choose the Test (if per-product data were collected):**
  - **If each participant rated all products (within-subjects for Product Type, between-subjects for Disclosure Group):** Use a **2 (Group A vs. Group B) × $k$ (Product Types) Mixed-Design ANOVA** (or a non-parametric **Aligned Rank Transform ANOVA** / separate **Mann–Whitney $U$ tests** per product if Likert normality is violated) to test the `Group × Product` interaction.
  - **If each participant was randomly assigned to view only one product type:** Use a **2 × $k$ Two-Way ANOVA** (or non-parametric **Scheirer–Ray–Hare / Kruskal–Wallis** interaction approach).

---

## 5. Scope and Limitations (Section 5.5 of `proposal.pdf` + Data Notes)
From **Section 5.5 (Scope and Limitations)** of `proposal.pdf`:
1. **Limited Geographic & Ad Generalizability:** The study focuses only on residents of Addis Ababa, so its findings may not represent Ethiopia as a whole or all types of AI-generated advertisements. As the capital city, Addis Ababa may differ from other parts of the country in exposure to AI and advertising.
2. **Self-Reported Intentions vs. Actual Behavior:** The study relies on self-reported questionnaire responses, which may not fully reflect actual consumer trust or real-world purchasing behavior.
3. **Scale Interpretation & Individual/Cultural Factors:** Participants may interpret 5-point rating scales differently, and cultural attitudes, familiarity with AI, personal characteristics, and other factors may influence their responses.

Additional **Data & Design Limitations** observed in the collected files:
4. **No Per-Product Breakdown:** Because the Google Forms only captured aggregate ratings across the ads, Research Question 2 (product-type differences) could not be tested.
5. **Unequal Group Sizes & Undocumented Randomization:** Data were collected via two separate Google Forms with unequal Addis Ababa sample sizes ($n = 36$ in Group A vs. $n = 24$ in Group B) and no recorded randomization log, so results are best interpreted as observed group differences.
6. **Narrow Age Profile:** 95% of Addis Ababa participants were aged 18–24, limiting generalizability to older consumers.

---

## 6. Step-by-Step Guide to Reproduce Every Result in jamovi

### Step 1: Open the Cleaned Dataset
1. Open **jamovi**.
2. Click the **☰ (Menu)** icon $\rightarrow$ **Open** $\rightarrow$ **Browse** $\rightarrow$ select `Data/Cleaned/cleaned_data.csv`.
3. Verify the **Measure Type** for key variables (double-click column headers to adjust if needed):
   - `Group` or `Group_Code`: **Nominal**
   - `Gender`, `Age_Group`, `Social_Media_Ad_Freq`: **Nominal** / **Ordinal**
   - `Ad_Trustworthiness_Num`, `Purchase_Intention_Num`, `Recommend_Intention_Num`, `Ad_Attractiveness_Num`, `Ad_Realism_Num`, `Product_Clarity_Num`: **Continuous** (so jamovi computes Means, SDs, $t$-tests, and Mann–Whitney $U$ on the 1–5 numeric scores).

### Step 2: Descriptive Statistics (Frequencies, Means, SDs)
1. Go to **Analyses** $\rightarrow$ **Exploration** $\rightarrow$ **Descriptives**.
2. Move `Gender`, `Age_Group`, `Social_Media_Ad_Freq`, `Ad_Trustworthiness`, `Purchase_Intention`, and `Recommend_Intention` into **Variables**, and check **Frequency tables**.
3. Move `Ad_Trustworthiness_Num`, `Purchase_Intention_Num`, `Recommend_Intention_Num`, `Ad_Attractiveness_Num`, `Ad_Realism_Num`, `Product_Clarity_Num`, and `Social_Media_Ad_Freq_Num` into **Variables**.
4. Move `Group` into **Split by** to get separate Group A and Group B statistics (remove `Split by` to get Overall $N = 60$ statistics).
5. Under **Statistics**, check **Mean**, **Std. deviation**, **Median**, **IQR**, **Minimum**, and **Maximum**.

### Step 3: Assumption Checks & RQ1 Group Comparisons
1. Go to **Analyses** $\rightarrow$ **T-Tests** $\rightarrow$ **Independent Samples T-Test**.
2. Move `Ad_Trustworthiness_Num`, `Purchase_Intention_Num`, `Recommend_Intention_Num`, `Ad_Attractiveness_Num`, `Ad_Realism_Num`, and `Product_Clarity_Num` into **Dependent Variables**.
3. Move `Group` into **Grouping Variable**.
4. Under **Tests**, check:
   - **Mann-Whitney U** (primary non-parametric test)
   - **Welch's** (parametric check that does not assume equal variances)
   - **Student's** (optional standard $t$-test)
5. Under **Assumption Checks**, check **Normality test** (Shapiro–Wilk) and **Homogeneity test** (Levene's).
6. Under **Additional Statistics**, check **Mean difference**, **Effect size** (Cohen's $d$ and Rank biserial correlation), and **Descriptives**.
7. *(Note on Holm–Bonferroni)*: Multiply the smaller of the two primary $p$-values (`Purchase_Intention_Num` or `Ad_Trustworthiness_Num`) by 2; the larger is multiplied by 1 (and capped at the smaller adjusted value if needed). Here: $0.00781 \times 2 = 0.01562$, and $0.00854 \times 1 = 0.00854 \rightarrow$ both Holm-adjusted $p = 0.0156$.

### Step 4: Gender Balance Check
1. Go to **Analyses** $\rightarrow$ **Frequencies** $\rightarrow$ **Independent Samples ($\chi^2$ test of association)**.
2. Move `Group` to **Rows** and `Gender` to **Columns** ($\chi^2 = 0.14$, $p = 0.711$).

### Step 5: How RQ2 Would Be Run in jamovi (If Per-Product Columns Existed)
- If each participant rated 3 products (columns `Trust_Product1`, `Trust_Product2`, `Trust_Product3`): go to **Analyses** $\rightarrow$ **ANOVA** $\rightarrow$ **Repeated Measures ANOVA**, define a 3-level Repeated Measures Factor (`Product_Type`), assign the 3 product columns, and put `Group` in **Between Subjects Factors** to test the `Product_Type * Group` interaction.
