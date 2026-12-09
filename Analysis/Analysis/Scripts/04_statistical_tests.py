"""
04_statistical_tests.py
Performs:
1. Correlation Analysis (Spearman & Pearson) -> Analysis/Statistical Tests/Correlation_Analysis/
2. Reliability Analysis (Cronbach's Alpha) -> Analysis/Statistical Tests/Reliability_Analysis/
3. Other Relevant Statistical Tests (Shapiro-Wilk, Levene, Mann-Whitney U, Welch t-test,
   Chi-square / Fisher's Exact, Kruskal-Wallis, Sensitivity N=66) -> Analysis/Statistical Tests/Other_Tests/
"""

import os
import json
import pandas as pd
import numpy as np
from scipy import stats

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CLEAN_DIR = os.path.join(BASE_DIR, "Analysis", "Cleaned_Data")
STAT_DIR = os.path.join(BASE_DIR, "Analysis", "Statistical Tests")
CORR_DIR = os.path.join(STAT_DIR, "Correlation_Analysis")
REL_DIR = os.path.join(STAT_DIR, "Reliability_Analysis")
OTHER_DIR = os.path.join(STAT_DIR, "Other_Tests")

for d in [CORR_DIR, REL_DIR, OTHER_DIR]:
    os.makedirs(d, exist_ok=True)

df_aa = pd.read_csv(os.path.join(CLEAN_DIR, "cleaned_dataset_addis_ababa.csv"))
df_all = pd.read_csv(os.path.join(CLEAN_DIR, "cleaned_dataset_all_responses.csv"))

LIKERT_COLS = [
    "Social_Media_Ad_Freq_Num",
    "Ad_Attractiveness_Num",
    "Ad_Realism_Num",
    "Product_Clarity_Num",
    "Ad_Trustworthiness_Num",
    "Purchase_Intention_Num",
    "Recommend_Intention_Num",
]


def run_correlation_analysis():
    rows = []
    for sub_label, sub_df in [
        ("Overall_AA (N=60)", df_aa),
        ("Control_Non_Disclosed (n=36)", df_aa[df_aa["Group"] == "Non_Disclosed"]),
        ("Experimental_AI_Disclosed (n=24)", df_aa[df_aa["Group"] == "AI_Disclosed"]),
    ]:
        cols = LIKERT_COLS + (["AI_Ad_Freq_Num"] if "Experimental" in sub_label else [])
        for i in range(len(cols)):
            for j in range(i + 1, len(cols)):
                c1, c2 = cols[i], cols[j]
                x, y = sub_df[c1], sub_df[c2]
                rho, p_s = stats.spearmanr(x, y)
                r, p_p = stats.pearsonr(x, y)
                rows.append(
                    {
                        "Sample": sub_label,
                        "Variable_1": c1,
                        "Variable_2": c2,
                        "N": len(sub_df),
                        "Spearman_rho": round(float(rho), 4),
                        "Spearman_p": round(float(p_s), 5),
                        "Significant_0.05": "Yes" if p_s < 0.05 else "No",
                        "Pearson_r": round(float(r), 4),
                        "Pearson_p": round(float(p_p), 5),
                    }
                )
    corr_pairs = pd.DataFrame(rows)
    spearman_mat = df_aa[LIKERT_COLS].corr(method="spearman").round(4)
    pearson_mat = df_aa[LIKERT_COLS].corr(method="pearson").round(4)

    # Partial Spearman correlations controlling for Group_Code (N=60)
    partial_rows = []
    g = df_aa["Group_Code"].values
    for i in range(len(LIKERT_COLS)):
        for j in range(i + 1, len(LIKERT_COLS)):
            c1, c2 = LIKERT_COLS[i], LIKERT_COLS[j]
            rx = stats.rankdata(df_aa[c1])
            ry = stats.rankdata(df_aa[c2])
            res_x = rx - np.polyval(np.polyfit(g, rx, 1), g)
            res_y = ry - np.polyval(np.polyfit(g, ry, 1), g)
            r_part, _ = stats.pearsonr(res_x, res_y)
            df_dof = len(df_aa) - 3
            t_part = r_part * np.sqrt(df_dof / (1 - r_part**2))
            p_part = 2 * stats.t.sf(np.abs(t_part), df=df_dof)
            partial_rows.append(
                {
                    "Variable_1": c1,
                    "Variable_2": c2,
                    "Control_Variable": "Group_Code",
                    "N": len(df_aa),
                    "df": df_dof,
                    "Partial_Spearman_rho": round(float(r_part), 4),
                    "t_stat": round(float(t_part), 4),
                    "p_value": round(float(p_part), 6),
                    "Significant_0.05": "Yes" if p_part < 0.05 else "No",
                }
            )
    partial_df = pd.DataFrame(partial_rows)

    out_path = os.path.join(CORR_DIR, "Correlation_Results.xlsx")
    with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
        corr_pairs.to_excel(writer, sheet_name="Pairwise_Correlations", index=False)
        partial_df.to_excel(writer, sheet_name="Partial_Spearman_N60", index=False)
        spearman_mat.to_excel(writer, sheet_name="Spearman_Matrix_N60")
        pearson_mat.to_excel(writer, sheet_name="Pearson_Matrix_N60")
    print(f"Saved {out_path}")
    return corr_pairs


def cronbach_alpha(df_items: pd.DataFrame):
    k = df_items.shape[1]
    item_vars = df_items.var(axis=0, ddof=1)
    total_var = df_items.sum(axis=1).var(ddof=1)
    alpha = (k / (k - 1)) * (1 - item_vars.sum() / total_var) if total_var > 0 else np.nan
    return float(alpha)


def run_reliability_analysis():
    constructs = [
        (
            "Ad_Perception_Scale (3 items)",
            ["Ad_Attractiveness_Num", "Ad_Realism_Num", "Product_Clarity_Num"],
            "Measures perceived visual attractiveness, realism, and product clarity.",
        ),
        (
            "Trust_and_Behavioral_Intentions (3 items)",
            ["Ad_Trustworthiness_Num", "Purchase_Intention_Num", "Recommend_Intention_Num"],
            "Measures advertisement trustworthiness, purchase intention, and recommendation intention.",
        ),
        (
            "Behavioral_Intention_Subscale (2 items)",
            ["Purchase_Intention_Num", "Recommend_Intention_Num"],
            "Measures downstream consumer behavioral intentions (purchase and word-of-mouth recommendation).",
        ),
        (
            "Combined_Ad_Response_Scale (6 items)",
            [
                "Ad_Attractiveness_Num",
                "Ad_Realism_Num",
                "Product_Clarity_Num",
                "Ad_Trustworthiness_Num",
                "Purchase_Intention_Num",
                "Recommend_Intention_Num",
            ],
            "Overall 6-item evaluative and behavioral response scale.",
        ),
    ]

    summary_rows = []
    item_rows = []

    for name, items, desc in constructs:
        sub = df_aa[items]
        alpha = cronbach_alpha(sub)
        if alpha >= 0.9:
            interp = "Excellent"
        elif alpha >= 0.8:
            interp = "Good"
        elif alpha >= 0.7:
            interp = "Acceptable"
        elif alpha >= 0.6:
            interp = "Questionable"
        elif alpha >= 0.5:
            interp = "Poor"
        else:
            interp = "Unacceptable"

        summary_rows.append(
            {
                "Construct": name,
                "Items": ", ".join(items),
                "Num_Items": len(items),
                "N": len(sub),
                "Cronbach_Alpha": round(alpha, 4),
                "Interpretation": interp,
                "Notes": desc,
            }
        )

        total_score = sub.sum(axis=1)
        for item in items:
            rest = sub.drop(columns=[item])
            corr_total, _ = stats.pearsonr(sub[item], rest.sum(axis=1))
            alpha_del = cronbach_alpha(rest) if len(items) > 2 else np.nan
            item_rows.append(
                {
                    "Construct": name,
                    "Item": item,
                    "Corrected_Item_Total_r": round(float(corr_total), 4),
                    "Alpha_if_Item_Deleted": round(float(alpha_del), 4) if not np.isnan(alpha_del) else "N/A (2-item scale)",
                }
            )

    out_path = os.path.join(REL_DIR, "Reliability_Results.xlsx")
    with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
        pd.DataFrame(summary_rows).to_excel(writer, sheet_name="Cronbach_Alpha_Summary", index=False)
        pd.DataFrame(item_rows).to_excel(writer, sheet_name="Item_Total_Statistics", index=False)
    print(f"Saved {out_path}")
    return summary_rows


def run_other_tests():
    # 1. Normality (Shapiro-Wilk) and Homogeneity of Variance (Levene)
    assump_rows = []
    ctrl = df_aa[df_aa["Group"] == "Non_Disclosed"]
    exp = df_aa[df_aa["Group"] == "AI_Disclosed"]

    for col in LIKERT_COLS:
        sw_c_stat, sw_c_p = stats.shapiro(ctrl[col])
        sw_e_stat, sw_e_p = stats.shapiro(exp[col])
        lev_stat, lev_p = stats.levene(ctrl[col], exp[col])
        assump_rows.append(
            {
                "Variable": col,
                "Shapiro_Control_W": round(float(sw_c_stat), 4),
                "Shapiro_Control_p": round(float(sw_c_p), 5),
                "Shapiro_Exp_W": round(float(sw_e_stat), 4),
                "Shapiro_Exp_p": round(float(sw_e_p), 5),
                "Levene_F": round(float(lev_stat), 4),
                "Levene_p": round(float(lev_p), 5),
            }
        )

    # 2. Group Comparisons (Control vs Experimental) - N=60 and Sensitivity N=66
    comp_rows = []
    for sample_lbl, dframe in [("AA_Residents_N60", df_aa), ("Sensitivity_All_N66", df_all)]:
        g0 = dframe[dframe["Group"] == "Non_Disclosed"]
        g1 = dframe[dframe["Group"] == "AI_Disclosed"]
        n0, n1 = len(g0), len(g1)
        for col in LIKERT_COLS:
            m0, s0 = g0[col].mean(), g0[col].std(ddof=1)
            m1, s1 = g1[col].mean(), g1[col].std(ddof=1)
            med0, med1 = g0[col].median(), g1[col].median()

            u_stat, u_p = stats.mannwhitneyu(g1[col], g0[col], alternative="two-sided")
            # Rank-biserial correlation r = 1 - (2U)/(n0*n1) (or signed from U)
            r_rb = (2 * u_stat) / (n0 * n1) - 1

            t_stat, t_p = stats.ttest_ind(g1[col], g0[col], equal_var=False)
            pooled_sd = np.sqrt(((n0 - 1) * s0**2 + (n1 - 1) * s1**2) / (n0 + n1 - 2))
            cohens_d = (m1 - m0) / pooled_sd if pooled_sd > 0 else 0.0

            comp_rows.append(
                {
                    "Sample": sample_lbl,
                    "Variable": col,
                    "Ctrl_n": n0,
                    "Ctrl_Mean": round(float(m0), 3),
                    "Ctrl_SD": round(float(s0), 3),
                    "Ctrl_Median": round(float(med0), 2),
                    "Exp_n": n1,
                    "Exp_Mean": round(float(m1), 3),
                    "Exp_SD": round(float(s1), 3),
                    "Exp_Median": round(float(med1), 2),
                    "Mean_Diff (Exp-Ctrl)": round(float(m1 - m0), 3),
                    "MannWhitney_U": round(float(u_stat), 1),
                    "MannWhitney_p": round(float(u_p), 5),
                    "MannWhitney_Holm_p": np.nan,
                    "Rank_Biserial_r": round(float(r_rb), 4),
                    "Welch_t": round(float(t_stat), 4),
                    "Welch_p": round(float(t_p), 5),
                    "Welch_Holm_p": np.nan,
                    "Cohens_d": round(float(cohens_d), 4),
                }
            )

    # Apply Holm-Bonferroni correction to the 2 primary outcomes defined in the proposal
    # (Ad_Trustworthiness_Num and Purchase_Intention_Num; m = 2).
    # Recommend_Intention_Num and ad perception items are secondary/exploratory outcomes.
    primary_outcomes = {"Ad_Trustworthiness_Num", "Purchase_Intention_Num"}
    secondary_outcomes = {"Recommend_Intention_Num", "Ad_Attractiveness_Num", "Ad_Realism_Num", "Product_Clarity_Num"}
    comp_df = pd.DataFrame(comp_rows)
    comp_df.insert(
        2,
        "Outcome_Tier",
        comp_df["Variable"].apply(
            lambda v: "Primary (m=2)" if v in primary_outcomes else ("Secondary" if v in secondary_outcomes else "Baseline")
        ),
    )
    for sample_lbl in ["AA_Residents_N60", "Sensitivity_All_N66"]:
        mask = (comp_df["Sample"] == sample_lbl) & (comp_df["Variable"].isin(primary_outcomes))
        for raw_col, adj_col in [("MannWhitney_p", "MannWhitney_Holm_p"), ("Welch_p", "Welch_Holm_p")]:
            sub_p = comp_df.loc[mask, raw_col].sort_values()
            m = len(sub_p)
            prev = 0.0
            for rank, (idx, p_val) in enumerate(sub_p.items()):
                adj = min(1.0, max(prev, p_val * (m - rank)))
                comp_df.loc[idx, adj_col] = round(float(adj), 5)
                prev = adj

    # 3. Categorical & Demographic Tests
    cat_rows = []
    # Gender vs Group
    ct_gen = pd.crosstab(df_aa["Group"], df_aa["Gender"])
    chi2_g, p_g, dof_g, _ = stats.chi2_contingency(ct_gen)
    cat_rows.append({
        "Test": "Chi-square: Group vs Gender (N=60)",
        "Statistic": round(float(chi2_g), 4),
        "df": int(dof_g),
        "p_value": round(float(p_g), 5),
        "Notes": f"Control: {dict(ct_gen.loc['Non_Disclosed'])}; Exp: {dict(ct_gen.loc['AI_Disclosed'])}",
    })

    # Trustworthiness (Agree/Strongly Agree vs Neither/Disagree/Strongly Disagree) vs Group
    df_aa_cat = df_aa.copy()
    df_aa_cat["Trust_Positive"] = df_aa_cat["Ad_Trustworthiness_Num"].apply(lambda x: "Positive (4-5)" if x >= 4 else "Neutral/Negative (1-3)")
    ct_tr = pd.crosstab(df_aa_cat["Group"], df_aa_cat["Trust_Positive"])
    chi2_t, p_t, dof_t, _ = stats.chi2_contingency(ct_tr)
    cat_rows.append({
        "Test": "Chi-square: Group vs Positive Trust (Agree/SA vs Other, N=60)",
        "Statistic": round(float(chi2_t), 4),
        "df": int(dof_t),
        "p_value": round(float(p_t), 5),
        "Notes": f"Control Positive: {ct_tr.loc['Non_Disclosed', 'Positive (4-5)']}/36; Exp Positive: {ct_tr.loc['AI_Disclosed', 'Positive (4-5)']}/24",
    })

    # Purchase Intention (Agree/Strongly Agree vs Other) vs Group
    df_aa_cat["Purch_Positive"] = df_aa_cat["Purchase_Intention_Num"].apply(lambda x: "Positive (4-5)" if x >= 4 else "Neutral/Negative (1-3)")
    ct_pu = pd.crosstab(df_aa_cat["Group"], df_aa_cat["Purch_Positive"])
    chi2_p, p_p, dof_p, _ = stats.chi2_contingency(ct_pu)
    cat_rows.append({
        "Test": "Chi-square: Group vs Positive Purchase Intention (Agree/SA vs Other, N=60)",
        "Statistic": round(float(chi2_p), 4),
        "df": int(dof_p),
        "p_value": round(float(p_p), 5),
        "Notes": f"Control Positive: {ct_pu.loc['Non_Disclosed', 'Positive (4-5)']}/36; Exp Positive: {ct_pu.loc['AI_Disclosed', 'Positive (4-5)']}/24",
    })

    # Gender differences on Trust and Purchase Intention (N=60)
    fem = df_aa[df_aa["Gender"] == "Female"]
    mal = df_aa[df_aa["Gender"] == "Male"]
    for col in ["Ad_Trustworthiness_Num", "Purchase_Intention_Num", "Recommend_Intention_Num"]:
        u_g, p_ug = stats.mannwhitneyu(fem[col], mal[col], alternative="two-sided")
        cat_rows.append({
            "Test": f"Mann-Whitney U: Gender difference on {col} (N=60)",
            "Statistic": round(float(u_g), 1),
            "df": "N/A",
            "p_value": round(float(p_ug), 5),
            "Notes": f"Female M={fem[col].mean():.2f} (n={len(fem)}), Male M={mal[col].mean():.2f} (n={len(mal)})",
        })

    # Within Experimental group: Kruskal-Wallis across AI_Disclosure_Trust_Impact on Trustworthiness & Purchase Intention
    for col in ["Ad_Trustworthiness_Num", "Purchase_Intention_Num"]:
        groups = [
            exp[exp["AI_Disclosure_Trust_Impact"] == lvl][col]
            for lvl in ["Yes it affected it", "Moderately affected", "No it is not affected"]
        ]
        kw_h, kw_p = stats.kruskal(*groups)
        means_str = ", ".join([f"{lvl}: M={g.mean():.2f} (n={len(g)})" for lvl, g in zip(["Affected", "Moderately", "Not affected"], groups)])
        cat_rows.append({
            "Test": f"Kruskal-Wallis: AI_Disclosure_Trust_Impact vs {col} (Exp n=24)",
            "Statistic": round(float(kw_h), 4),
            "df": 2,
            "p_value": round(float(kw_p), 5),
            "Notes": means_str,
        })

    out_path = os.path.join(OTHER_DIR, "Statistical_Tests_Results.xlsx")
    with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
        comp_df.to_excel(writer, sheet_name="Group_Comparisons", index=False)
        pd.DataFrame(assump_rows).to_excel(writer, sheet_name="Normality_and_Levene", index=False)
        pd.DataFrame(cat_rows).to_excel(writer, sheet_name="Categorical_and_Subgroup", index=False)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    run_correlation_analysis()
    run_reliability_analysis()
    run_other_tests()
