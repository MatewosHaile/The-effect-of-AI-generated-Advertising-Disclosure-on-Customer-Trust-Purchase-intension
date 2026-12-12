# Data Dictionary

## Source & Files
- **Untouched Raw Exports:** `docs/non-disclosed` (Group A: No AI disclosure, 38 rows) and `docs/ai disclosed` (Group B: AI disclosure, 28 rows).
- **Combined Raw Archive:** [original_responses.csv](file:///c:/IMPO/analysis/Data/Raw/original_responses.csv) and [original_responses.xlsx](file:///c:/IMPO/analysis/Data/Raw/original_responses.xlsx) (all 66 raw responses preserved verbatim with `Group` and `Source_File` tags).
- **Cleaned Analytic Dataset:** [cleaned_data.csv](file:///c:/IMPO/analysis/Data/Cleaned/cleaned_data.csv) and [cleaned_data.xlsx](file:///c:/IMPO/analysis/Data/Cleaned/cleaned_data.xlsx) ($N = 60$ Addis Ababa residents: Group A $n = 36$, Group B $n = 24$). The Excel workbook also includes `All_Consented_N66`, `Removed_Rows_N6`, and `Cleaning_Log`.

---

## Variables in `cleaned_data.csv`

| Column Name | Original Questionnaire Item | Scale / Allowed Values | Type | jamovi Measure | Group Scope |
|---|---|---|---|---|---|
| `Participant_ID` | Anonymized row ID assigned during cleaning | `A_01`–`A_38`, `B_01`–`B_28` | String | ID | Both |
| `Group` | Experimental condition (from source file) | `Group A (No AI disclosure)`, `Group B (AI disclosure)` | Categorical | Nominal | Both |
| `Group_Code` | Numeric code for `Group` | `0` = Group A (No AI disclosure), `1` = Group B (AI disclosure) | Integer | Nominal | Both |
| `Timestamp` | Google Forms submission timestamp | `YYYY/MM/DD HH:MM:SS AM/PM GMT+3` | String | Nominal | Both |
| `Consent` | *Do you agree to volunteer to participate in this questionnaire.* | `Yes i do` (100% of responses) | Categorical | Nominal | Both |
| `Lives_in_AA` | *Do you currently live in addis ababa* | `Yes` (included in $N=60$), `No` (excluded from $N=60$) | Categorical | Nominal | Both |
| `Gender` | *A gender of participant* | `Female`, `Male` | Categorical | Nominal | Both |
| `Age_Group` | *What age group do you belong to* | `18-24 years old`, `24-30 years old` | Categorical | Ordinal | Both |
| `Social_Media_Ad_Freq` | *How frequently do you encounter advertisements on social media?* | `Never`, `Rarely`, `Sometimes`, `Frequently`, `Very frequently` | Categorical | Ordinal | Both |
| `AI_Ad_Encounter_Freq` | *How frequently do you encountered AI generated advertisements on social media ?* | Same 5-point frequency scale (`NaN` for Group A) | Categorical | Ordinal | Group B only |
| `Ad_Attractiveness` | *How attractive did you find the [Ai generated] advertisement of the products* | `Not attractive at all` to `Very attractive` (`"Attract"` standardized to `"Attractive"`) | Categorical | Ordinal | Both |
| `Ad_Realism` | *How realistic did the [ai generated] advertisements appear to you?* | `Not realistic at all` to `Very realistic` (`"slightly realistic"` standardized to `"Slightly realistic"`) | Categorical | Ordinal | Both |
| `Product_Clarity` | *How clearly did you understand the product being advertised?* | `Not clear at all` to `Very clear` | Categorical | Ordinal | Both |
| `Ad_Trustworthiness` | *I consider this [ai generated] advertisement trustworthy* | `Strongly disagree` to `Strongly agree` | Categorical | Ordinal | Both |
| `AI_Disclosure_Trust_Impact` | *Knowing that AI was used to create the advertisement affects how much I trust the product* | `No it is not affected`, `Moderately affected`, `Yes it affected it` (`NaN` for Group A) | Categorical | Ordinal | Group B only |
| `Purchase_Intention` | *I would consider purchasing this product.* | `Strongly disagree` to `Strongly agree` | Categorical | Ordinal | Both |
| `Recommend_Intention` | *I would consider recommending this product to others.* | `Strongly disagree` to `Strongly agree` | Categorical | Ordinal | Both |
| `Social_Media_Ad_Freq_Num` | Numeric encoding of `Social_Media_Ad_Freq` | `1` = Never, `2` = Rarely, `3` = Sometimes, `4` = Frequently, `5` = Very frequently | Integer | Continuous | Both |
| `AI_Ad_Encounter_Freq_Num` | Numeric encoding of `AI_Ad_Encounter_Freq` | `1`–`5` (`NaN` for Group A) | Float/Int | Continuous | Group B only |
| `Ad_Attractiveness_Num` | Numeric encoding of `Ad_Attractiveness` | `1` = Not attractive at all … `5` = Very attractive | Integer | Continuous | Both |
| `Ad_Realism_Num` | Numeric encoding of `Ad_Realism` | `1` = Not realistic at all … `5` = Very realistic | Integer | Continuous | Both |
| `Product_Clarity_Num` | Numeric encoding of `Product_Clarity` | `1` = Not clear at all … `5` = Very clear | Integer | Continuous | Both |
| `Ad_Trustworthiness_Num` | Numeric encoding of `Ad_Trustworthiness` (**Primary Outcome 1**) | `1` = Strongly disagree … `5` = Strongly agree | Integer | Continuous | Both |
| `AI_Disclosure_Trust_Impact_Num` | Numeric encoding of `AI_Disclosure_Trust_Impact` | `0` = No it is not affected, `1` = Moderately affected, `2` = Yes it affected it (`NaN` for Group A) | Float/Int | Ordinal | Group B only |
| `Purchase_Intention_Num` | Numeric encoding of `Purchase_Intention` (**Primary Outcome 2**) | `1` = Strongly disagree … `5` = Strongly agree | Integer | Continuous | Both |
| `Recommend_Intention_Num` | Numeric encoding of `Recommend_Intention` | `1` = Strongly disagree … `5` = Strongly agree | Integer | Continuous | Both |
