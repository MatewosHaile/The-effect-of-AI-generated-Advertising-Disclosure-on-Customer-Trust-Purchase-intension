# Analysis Notes

**Study:** *The Effect of AI-Generated Advertising Disclosure on Consumer Trust and Purchase Intention: An Experimental Study in Addis Ababa, Ethiopia*  
**Raw Sources (untouched):** `Data/Raw/original_responses.xlsx (Group_A_Non_Disclosed)` (Group A: No AI disclosure) and `Data/Raw/original_responses.xlsx (Group_B_AI_Disclosed)` (Group B: AI disclosure)  
**Cleaned Primary Sample:** `Data/Cleaned/cleaned_data.csv` ($N = 72$ Addis Ababa residents)

---

## 1. Data Completeness and Cleaning Summary
- **Total raw responses:** **78** (39 in Group A from `Data/Raw/original_responses.xlsx (Group_A_Non_Disclosed)`; 39 in Group B from `Data/Raw/original_responses.xlsx (Group_B_AI_Disclosed)`).
- **Missing values:** **0** missing values across all columns in both raw files.
- **Informed consent:** **78 out of 78 (100%)** agreed to participate (`"Yes i do"`).
- **Target population screening (Addis Ababa residents):** Per Section 5.1 of `proposal.pdf`, the target population is residents of Addis Ababa (planned sample ~60–100). **6 respondents** answered `"No"` to *"Do you currently live in addis ababa"* and were removed from the primary analytic sample:
  - Group A removed (2): `A_09`, `A_33`
  - Group B removed (4): `B_06`, `B_09`, `B_11`, `B_28`
  - **Final primary sample:** **$N = 72$** (Group A = 37, Group B = 35). All 78 consented rows are preserved in `All_Consented_N78` inside [cleaned_data.xlsx](../Data/Cleaned/cleaned_data.xlsx) for sensitivity checking.
- **Duplicate check:** 0 exact duplicates. One pair in Group A (`A_24` and `A_35`) had identical non-timestamp answers submitted 14 hours and 23 minutes apart (`2026/12/08 10:26:44 PM` and `2026/12/09 12:50:09 PM`) matching the most common answer pattern; both were kept. Group B had 0 non-timestamp duplicates.
- **Text standardization (no answers changed or invented):**
  - `"Attract"` $\rightarrow$ `"Attractive"` for `A_01` and `A_02` (both map to `4`).
  - `"slightly realistic"` $\rightarrow$ `"Slightly realistic"` (case normalization; both map to `2`).
  - Extra spaces in headers and text were trimmed; Group B-only items (`AI_Ad_Encounter_Freq`, `AI_Disclosure_Trust_Impact`) were left blank (`NaN`) for Group A.

---

## 2. Participant Characteristics ($N = 72$)
- **Gender:** 37 Female (51.4%) and 35 Male (48.6%). Group A had 22 Female (59.5%) and 15 Male (40.5%); Group B had 15 Female (42.9%) and 20 Male (57.1%). A Chi-square test confirmed no statistically significant gender imbalance between groups ($\chi^2 = 1.38$, $df = 1$, $p = 0.241$).
- **Age Group:** 69 respondents (95.8%) were **18–24 years old** (34 in Group A, 35 in Group B), and 3 respondents (4.2%) were **24–30 years old** (all 3 in Group A).
- **Social Media Ad Exposure:** Overall Mean = 4.00 (SD = 0.77) on a 1–5 scale. Most respondents saw social media ads `Frequently` (45.8%), `Very frequently` (27.8%), or `Sometimes` (25.0%); only 1 person (1.4%) said `Rarely`.
- **AI Ad Encounter Frequency (Group B only, $n = 35$):** 48.6% `Frequently`, 31.4% `Sometimes`, 17.1% `Very frequently`, 2.9% `Rarely`.

---

## 3. Research Question 1: Does AI Disclosure Affect Trust and Purchase Intention?

### Assumption Checks
Before choosing the group-comparison test, we checked normality and equal variances for all 5-point Likert items:
1. **Normality (Shapiro–Wilk test):** Violated in both groups for every outcome ($p \le 0.0044$ in all cases; for Trust and Purchase Intention, $p \le 0.00025$). This is expected because 5-point Likert items are discrete ordinal scores.
2. **Equal Variances (Levene's test):** Satisfied for all outcomes ($p = 0.384$ to $0.939$).

**Test Choice:** Because the normality assumption is not met and the outcomes are 5-point ordinal scales, we use the **two-sided Mann–Whitney $U$ test** (with rank-biserial correlation $r$ as effect size) as the primary test, and report **Welch's independent-samples $t$-test** (with Cohen's $d$) alongside it as a parametric check. To control false positives across the two primary outcomes, we also report **Holm–Bonferroni adjusted $p$-values**.

### Main Findings (Simple English)
Participants who were told the ads were created with AI (**Group B, $n = 35$**) reported **significantly lower trust** and **significantly lower purchase intention** than participants who viewed the exact same ads without AI disclosure (**Group A, $n = 37$**):

| Outcome (1–5 Scale) | Group A Mean (SD) | Group B Mean (SD) | Difference (B − A) | Mann–Whitney $U$ ($p$) | Holm-Adjusted $p$ | Effect Size ($r$ / Cohen's $d$) | Welch's $t$ ($p$) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Consumer Trust** (Primary) | 3.41 (0.83) | 2.89 (0.83) | **−0.52** (lower in B) | $U = 431.5$ ($p = 0.0102$) | **$p = 0.0153$** | $r = -0.33$ / $d = -0.62$ | $t = -2.65$ ($p = 0.0100$) |
| **Purchase Intention** (Primary) | 3.62 (0.89) | 3.06 (0.84) | **−0.56** (lower in B) | $U = 422.5$ ($p = 0.0076$) | **$p = 0.0153$** | $r = -0.35$ / $d = -0.65$ | $t = -2.77$ ($p = 0.0072$) |
| Recommendation Intention | 3.32 (0.94) | 2.83 (0.86) | −0.50 (lower in B) | $U = 473.5$ ($p = 0.0398$) | — | $r = -0.27$ / $d = -0.55$ | $t = -2.33$ ($p = 0.0224$) |
| Ad Realism | 2.89 (1.05) | 2.46 (0.95) | −0.43 (lower in B) | $U = 475.5$ ($p = 0.0443$) | — | $r = -0.27$ / $d = -0.43$ | $t = -1.85$ ($p = 0.0692$) |
| Ad Attractiveness | 3.41 (0.98) | 3.03 (0.95) | −0.38 (not sig.) | $U = 515.5$ ($p = 0.1213$) | — | $r = -0.20$ / $d = -0.39$ | $t = -1.65$ ($p = 0.1037$) |
| Product Clarity | 3.43 (1.04) | 3.46 (1.01) | +0.02 (not sig.) | $U = 646.0$ ($p = 0.9905$) | — | $r = -0.002$ / $d = +0.02$ | $t = +0.10$ ($p = 0.9189$) |

- **What this means in plain English:** Showing an AI disclosure statement lowered average consumer trust by **0.52 points** and lowered average purchase intention by **0.56 points** on the 5-point scale. Both differences are statistically significant ($p_{\text{Holm}} = 0.0153$) with medium-to-large negative effect sizes ($|d| = 0.62\text{–}0.65$).
- **Secondary & non-significant findings (reported honestly):** Recommendation Intention was significantly lower in Group B ($p = 0.0398$). Ad Realism was borderline lower on Mann–Whitney $U$ ($p = 0.0443$) but non-significant on Welch's $t$-test ($p = 0.0692$). **Ad Attractiveness** ($p = 0.1213$) and **Product Clarity** ($p = 0.9905$) showed **no statistically significant difference**.
- **Within Group B ($n = 35$):** 42.9% (15/35) said knowing AI was used affected their trust (`Yes it affected it`), 31.4% (11/35) said `Moderately affected`, and 25.7% (9/35) said `No it is not affected`.
- **Sensitivity Check ($N = 78$):** Including the 6 non-Addis Ababa residents gave the same conclusion: Trust ($p_{\text{Holm}} = 0.0255$) and Purchase Intention ($p_{\text{Holm}} = 0.0078$) remained significantly lower in Group B.

---

## 4. Research Question 2 & Specific Objective 3: Product-Type Differences
- **Data Status:** **Research Question 2 and Specific Objective 3 could not be tested.** Neither raw questionnaire file (`Data/Raw/original_responses.xlsx (Group_A_Non_Disclosed)` or `Data/Raw/original_responses.xlsx (Group_B_AI_Disclosed)`) contains any product-specific questions, product identifiers, or record of which product each rating refers to. Each respondent gave only one overall rating across the viewed advertisements (*"of the products"*, *"this product"*). Per study rules, no product-level results were estimated or created.
- **Measurement of Primary Outcomes (Single Items):**
  - **Consumer Trust (single item, 1–5 Likert scale):**
    - Group A (`Data/Raw/original_responses.xlsx (Group_A_Non_Disclosed)`): `"I consider this advertisement trustworthy "`
    - Group B (`Data/Raw/original_responses.xlsx (Group_B_AI_Disclosed)`): `"I consider this ai generated advertisement trustworthy "`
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
4. **No Per-Product Breakdown:** Because the Google Forms only captured aggregate ratings across the ads, Research Question 2 and Specific Objective 3 could not be tested.
5. **Undocumented Randomization:** Data were collected via two separate Google Forms ($n = 37$ in Group A vs. $n = 35$ in Group B) with no recorded randomization log, so results are best interpreted as observed group differences.
6. **Narrow Age Profile:** 95.8% of Addis Ababa participants were aged 18–24, limiting generalizability to older consumers.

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
4. Move `Group` into **Split by** to get separate Group A and Group B statistics (remove `Split by` to get Overall $N = 72$ statistics).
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
7. *(Note on Holm–Bonferroni)*: Multiply the smaller of the two primary $p$-values (`Purchase_Intention_Num` or `Ad_Trustworthiness_Num`) by 2; the larger is multiplied by 1 (and capped at the smaller adjusted value if needed). Here: $0.007643 \times 2 = 0.015286$, and $0.010182 \times 1 = 0.010182 \rightarrow$ both Holm-adjusted $p = 0.0153$.

### Step 4: Gender Balance Check
1. Go to **Analyses** $\rightarrow$ **Frequencies** $\rightarrow$ **Independent Samples ($\chi^2$ test of association)**.
2. Move `Group` to **Rows** and `Gender` to **Columns** ($\chi^2 = 1.38$, $p = 0.241$).

### Step 5: How RQ2 Would Be Run in jamovi (If Per-Product Columns Existed)
- If each participant rated 3 products (columns `Trust_Product1`, `Trust_Product2`, `Trust_Product3`): go to **Analyses** $\rightarrow$ **ANOVA** $\rightarrow$ **Repeated Measures ANOVA**, define a 3-level Repeated Measures Factor (`Product_Type`), assign the 3 product columns, and put `Group` in **Between Subjects Factors** to test the `Product_Type * Group` interaction.
