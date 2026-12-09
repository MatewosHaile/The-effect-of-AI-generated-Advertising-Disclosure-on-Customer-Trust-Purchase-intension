"""
02_descriptive_statistics.py
Generates Frequency_Tables.xlsx and Descriptive_Statistics.xlsx
inside Analysis/Descriptive Statistics/
"""

import os
import pandas as pd
import numpy as np
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CLEAN_DIR = os.path.join(BASE_DIR, "Analysis", "Cleaned_Data")
DESC_DIR = os.path.join(BASE_DIR, "Analysis", "Descriptive Statistics")
os.makedirs(DESC_DIR, exist_ok=True)

df_aa = pd.read_csv(os.path.join(CLEAN_DIR, "cleaned_dataset_addis_ababa.csv"))
df_all = pd.read_csv(os.path.join(CLEAN_DIR, "cleaned_dataset_all_responses.csv"))


def make_freq_table(df: pd.DataFrame, col: str, order: list) -> pd.DataFrame:
    ctrl = df[df["Group"] == "Non_Disclosed"][col].value_counts()
    exp = df[df["Group"] == "AI_Disclosed"][col].value_counts()
    tot = df[col].value_counts()

    n_ctrl = len(df[df["Group"] == "Non_Disclosed"])
    n_exp = len(df[df["Group"] == "AI_Disclosed"])
    n_tot = len(df)

    rows = []
    for cat in order:
        c_n = int(ctrl.get(cat, 0))
        e_n = int(exp.get(cat, 0))
        t_n = int(tot.get(cat, 0))
        rows.append(
            {
                "Response Category": cat,
                "Control (n)": c_n,
                "Control (%)": round(100 * c_n / n_ctrl, 2) if n_ctrl else 0.0,
                "Experimental (n)": e_n,
                "Experimental (%)": round(100 * e_n / n_exp, 2) if n_exp else 0.0,
                "Total (n)": t_n,
                "Total (%)": round(100 * t_n / n_tot, 2) if n_tot else 0.0,
            }
        )
    rows.append(
        {
            "Response Category": "Total",
            "Control (n)": n_ctrl,
            "Control (%)": 100.0,
            "Experimental (n)": n_exp,
            "Experimental (%)": 100.0,
            "Total (n)": n_tot,
            "Total (%)": 100.0,
        }
    )
    return pd.DataFrame(rows)


def make_single_group_freq(df: pd.DataFrame, col: str, order: list, group_name: str) -> pd.DataFrame:
    sub = df[df["Group"] == group_name]
    vc = sub[col].value_counts()
    n = len(sub)
    rows = []
    for cat in order:
        cnt = int(vc.get(cat, 0))
        rows.append(
            {
                "Response Category": cat,
                f"{group_name} (n)": cnt,
                f"{group_name} (%)": round(100 * cnt / n, 2) if n else 0.0,
            }
        )
    rows.append(
        {
            "Response Category": "Total",
            f"{group_name} (n)": n,
            f"{group_name} (%)": 100.0,
        }
    )
    return pd.DataFrame(rows)


def style_workbook(wb):
    header_fill = PatternFill("solid", fgColor="1F4E79")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    bold_font = Font(bold=True, size=10)
    thin = Side(border_style="thin", color="D9D9D9")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for ws in wb.worksheets:
        for col in ws.columns:
            max_len = 0
            col_letter = col[0].column_letter
            for cell in col:
                cell.border = border
                if cell.row == 1:
                    cell.fill = header_fill
                    cell.font = header_font
                    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
                elif cell.value == "Total" or (isinstance(cell.value, str) and cell.value.startswith("===")):
                    cell.font = bold_font
                max_len = max(max_len, len(str(cell.value or "")))
            ws.column_dimensions[col_letter].width = min(max(max_len + 4, 14), 45)


def build_frequency_tables():
    out_path = os.path.join(DESC_DIR, "Frequency_Tables.xlsx")

    freq_specs = [
        ("Residency_All_N66", df_all, "Lives_in_AA", ["Yes", "No"]),
        ("Consent_N60", df_aa, "Consent", ["Yes i do", "No i don't"]),
        ("Gender_N60", df_aa, "Gender", ["Female", "Male"]),
        ("Age_Group_N60", df_aa, "Age_Group", ["18-24 years old", "24-30 years old"]),
        (
            "Social_Media_Ad_Freq_N60",
            df_aa,
            "Social_Media_Ad_Freq",
            ["Never", "Rarely", "Sometimes", "Frequently", "Very frequently"],
        ),
        (
            "Ad_Attractiveness_N60",
            df_aa,
            "Ad_Attractiveness",
            [
                "Not attractive at all",
                "Slightly attractive",
                "Moderately attractive",
                "Attractive",
                "Very attractive",
            ],
        ),
        (
            "Ad_Realism_N60",
            df_aa,
            "Ad_Realism",
            [
                "Not realistic at all",
                "Slightly realistic",
                "Moderately realistic",
                "Realistic",
                "Very realistic",
            ],
        ),
        (
            "Product_Clarity_N60",
            df_aa,
            "Product_Clarity",
            [
                "Not clear at all",
                "Slightly clear",
                "Moderately clear",
                "Clear",
                "Very clear",
            ],
        ),
        (
            "Ad_Trustworthiness_N60",
            df_aa,
            "Ad_Trustworthiness",
            [
                "Strongly disagree",
                "Disagree",
                "Neither agree nor disagree",
                "Agree",
                "Strongly agree",
            ],
        ),
        (
            "Purchase_Intention_N60",
            df_aa,
            "Purchase_Intention",
            [
                "Strongly disagree",
                "Disagree",
                "Neither agree nor disagree",
                "Agree",
                "Strongly agree",
            ],
        ),
        (
            "Recommend_Intention_N60",
            df_aa,
            "Recommend_Intention",
            [
                "Strongly disagree",
                "Disagree",
                "Neither agree nor disagree",
                "Agree",
                "Strongly agree",
            ],
        ),
    ]

    with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
        for sheet_name, dframe, col, order in freq_specs:
            tbl = make_freq_table(dframe, col, order)
            tbl.to_excel(writer, sheet_name=sheet_name, index=False)

        # Experimental-only items
        t_ai_freq = make_single_group_freq(
            df_aa,
            "AI_Ad_Freq",
            ["Never", "Rarely", "Sometimes", "Frequently", "Very frequently"],
            "AI_Disclosed",
        )
        t_ai_freq.to_excel(writer, sheet_name="AI_Ad_Freq_Exp_N24", index=False)

        t_impact = make_single_group_freq(
            df_aa,
            "AI_Disclosure_Trust_Impact",
            ["Yes it affected it", "Moderately affected", "No it is not affected"],
            "AI_Disclosed",
        )
        t_impact.to_excel(writer, sheet_name="AI_Trust_Impact_Exp_N24", index=False)

        style_workbook(writer.book)

    print(f"Saved {out_path}")


def compute_summary_stats(df: pd.DataFrame, cols: list, label: str) -> pd.DataFrame:
    rows = []
    for col in cols:
        s = df[col].dropna()
        q1, q3 = s.quantile(0.25), s.quantile(0.75)
        rows.append(
            {
                "Sample / Group": label,
                "Variable": col,
                "N": int(len(s)),
                "Mean": round(float(s.mean()), 3),
                "SD": round(float(s.std(ddof=1)), 3),
                "Median": round(float(s.median()), 3),
                "IQR": round(float(q3 - q1), 3),
                "Min": round(float(s.min()), 3),
                "Max": round(float(s.max()), 3),
                "Skewness": round(float(s.skew()), 3),
                "Kurtosis": round(float(s.kurtosis()), 3),
            }
        )
    return pd.DataFrame(rows)


def build_descriptive_stats():
    out_path = os.path.join(DESC_DIR, "Descriptive_Statistics.xlsx")
    num_cols = [
        "Social_Media_Ad_Freq_Num",
        "Ad_Attractiveness_Num",
        "Ad_Realism_Num",
        "Product_Clarity_Num",
        "Ad_Trustworthiness_Num",
        "Purchase_Intention_Num",
        "Recommend_Intention_Num",
        "Ad_Perception_Index",
        "Behavioral_Intention_Index",
    ]

    overall_aa = compute_summary_stats(df_aa, num_cols, "Overall AA (N=60)")
    ctrl_aa = compute_summary_stats(
        df_aa[df_aa["Group"] == "Non_Disclosed"], num_cols, "Control: Non-Disclosed (n=36)"
    )
    exp_aa = compute_summary_stats(
        df_aa[df_aa["Group"] == "AI_Disclosed"],
        num_cols + ["AI_Ad_Freq_Num"],
        "Experimental: AI-Disclosed (n=24)",
    )
    combined_aa = pd.concat([overall_aa, ctrl_aa, exp_aa], ignore_index=True)

    # Sensitivity: N=66
    overall_all = compute_summary_stats(df_all, num_cols, "Overall All (N=66)")
    ctrl_all = compute_summary_stats(
        df_all[df_all["Group"] == "Non_Disclosed"], num_cols, "Control: Non-Disclosed (n=38)"
    )
    exp_all = compute_summary_stats(
        df_all[df_all["Group"] == "AI_Disclosed"],
        num_cols + ["AI_Ad_Freq_Num"],
        "Experimental: AI-Disclosed (n=28)",
    )
    combined_all = pd.concat([overall_all, ctrl_all, exp_all], ignore_index=True)

    with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
        combined_aa.to_excel(writer, sheet_name="AA_Residents_N60", index=False)
        ctrl_aa.to_excel(writer, sheet_name="Control_AA_n36", index=False)
        exp_aa.to_excel(writer, sheet_name="Experimental_AA_n24", index=False)
        combined_all.to_excel(writer, sheet_name="Sensitivity_All_N66", index=False)
        style_workbook(writer.book)

    print(f"Saved {out_path}")


if __name__ == "__main__":
    build_frequency_tables()
    build_descriptive_stats()
