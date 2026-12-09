# Data Cleaning Log

**Project:** *The Effect of AI-Generated Advertising Disclosure on Consumer Trust and Purchase Intention: An Experimental Study in Addis Ababa, Ethiopia*  
**Date:** December 10, 2026  
**Script:** `Analysis/Scripts/01_data_cleaning.py`

---

## 1. Raw Data Sources Preserved
Two raw response files exported from Google Forms were inspected and preserved unmodified in `docs/`:
1. `docs/non-disclosed` (Control Group — No AI Disclosure): **38 responses**, 12 columns.
2. `docs/ai disclosed` (Experimental Group — AI Disclosure): **28 responses**, 14 columns.
- **Total raw responses collected:** **66 responses**.

---

## 2. Structural & Schema Alignment
The two Google Forms instruments contained identical core items, with minor wording and structural differences:
1. **Group-specific items in Experimental (`docs/ai disclosed`):**
   - `How frequently do you encountered AI generated advertisements  on social media ?` (column 6; absent from Control).
   - `Knowing that AI was used to create the advertisement affects how much I trust the product` (column 11; absent from Control).
   - These columns were retained in the unified dataset and set to `NaN` for Control group respondents.
2. **Column name standardization:**
   - Removed extra internal/trailing spaces (e.g., `"Do  you agree to  volunteer..."`, `"I consider this advertisement trustworthy "`).
   - Unified experimental wording (`"Ai generated advertisement"`, `"ai generated advertisements"`) with control wording (`"advertisement"`, `"advertisements"`) under clean variable names (`Ad_Attractiveness`, `Ad_Realism`, `Product_Clarity`, `Ad_Trustworthiness`, `Purchase_Intention`, `Recommend_Intention`).
   - Added `Group` (`Non_Disclosed` vs. `AI_Disclosed`), `Group_Code` (`0` vs. `1`), and anonymized `Respondent_ID` (`CTL_01`–`CTL_38`, `EXP_01`–`EXP_28`).

---

## 3. Missing Values, Consent, and Duplicate Checks
1. **Missing values:** `0` missing values across all columns in both raw files.
2. **Informed consent:** `66/66` (`100.0%`) respondents selected `"Yes i do"` for voluntary participation. Zero respondents declined consent.
3. **Duplicate response check:**
   - `AI_Disclosed`: `0` exact duplicates and `0` duplicates excluding `Timestamp`.
   - `Non_Disclosed`: `0` exact duplicates; `1` pair of rows (`CTL_24` at `2026/12/08 10:26:44 PM GMT+3` and `CTL_35` at `2026/12/09 12:50:09 PM GMT+3`) shared identical response values across all 11 non-timestamp columns. Because these submissions occurred **14 hours and 23 minutes apart** and reflect the modal response profile (Female, 18–24 years old, Frequently, Moderately attractive/realistic/clear, Agree/Agree/Neither), there is insufficient evidence of duplicate submission by the same individual. **Decision:** Both rows were retained.

---

## 4. Text Standardization & Typo Corrections
1. **`Ad_Attractiveness`:** In `docs/non-disclosed`, rows 1 and 2 (`CTL_01`, `CTL_02`) contained the truncated label `"Attract"` instead of `"Attractive"`. Standardized `"Attract"` $\rightarrow$ `"Attractive"` (both map to `4` on the 5-point scale).
2. **`Ad_Realism`:** Both raw files contained lowercase `"slightly realistic"` alongside Title/Sentence-case labels (`"Not realistic at all"`, `"Moderately realistic"`, `"Realistic"`, `"Very realistic"`). Standardized `"slightly realistic"` $\rightarrow$ `"Slightly realistic"`.
3. Whitespace trimmed across all string fields.

---

## 5. Inclusion Criterion Screening (Addis Ababa Residency)
The research proposal explicitly defines the target population as **residents of Addis Ababa, Ethiopia**, with a target sample of **60–100 participants**, and the questionnaire includes the screening item *"Do you currently live in addis ababa"*:
- **Control (`Non_Disclosed`):** 36 `"Yes"`, 2 `"No"` (`CTL_09`, `CTL_33`).
- **Experimental (`AI_Disclosed`):** 24 `"Yes"`, 4 `"No"` (`EXP_06`, `EXP_09`, `EXP_11`, `EXP_28`).
- **Total Addis Ababa residents:** **60** (36 Control, 24 Experimental).
- **Decision:** Rather than silently deleting the 6 non-resident responses, two cleaned datasets were saved:
  1. **Primary Analytic Sample (`cleaned_dataset_addis_ababa.csv` / `.xlsx`, $N = 60$):** Strictly enforces the Addis Ababa residency inclusion criterion.
  2. **Full Collected Sample (`cleaned_dataset_all_responses.csv` / `.xlsx`, $N = 66$):** Retains all 66 valid consented responses with a `Lives_in_AA` flag for sensitivity analysis.

---

## 6. Variable Encoding
- **Binary:** `Group_Code` (`Non_Disclosed = 0`, `AI_Disclosed = 1`), `Gender_Code` (`Female = 0`, `Male = 1`), `Lives_in_AA_Code` (`No = 0`, `Yes = 1`).
- **Frequency (1–5):** `Never = 1`, `Rarely = 2`, `Sometimes = 3`, `Frequently = 4`, `Very frequently = 5`.
- **Ad Attractiveness (1–5):** `Not attractive at all = 1` to `Very attractive = 5`.
- **Ad Realism (1–5):** `Not realistic at all = 1` to `Very realistic = 5`.
- **Product Clarity (1–5):** `Not clear at all = 1` to `Very clear = 5`.
- **Agreement Likert (1–5):** `Strongly disagree = 1`, `Disagree = 2`, `Neither agree nor disagree = 3`, `Agree = 4`, `Strongly agree = 5` (for `Ad_Trustworthiness_Num`, `Purchase_Intention_Num`, `Recommend_Intention_Num`).
- **AI Disclosure Trust Impact (`AI_Disclosed` only):** `No it is not affected = 0`, `Moderately affected = 1`, `Yes it affected it = 2`.
- **Composite Indices:** `Ad_Perception_Index` (mean of Attractiveness, Realism, Clarity) and `Behavioral_Intention_Index` (mean of Purchase Intention and Recommendation Intention).
