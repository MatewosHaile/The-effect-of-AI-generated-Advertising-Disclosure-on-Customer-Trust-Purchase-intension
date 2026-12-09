"""
01_data_cleaning.py
Data preparation, cleaning, standardization, and encoding for:
"The Effect of AI-Generated Advertising Disclosure on Consumer Trust and Purchase Intention"
"""

import os
import pandas as pd
import numpy as np

# Paths
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RAW_AI_PATH = os.path.join(BASE_DIR, "docs", "ai disclosed")
RAW_NO_PATH = os.path.join(BASE_DIR, "docs", "non-disclosed")
CLEAN_DIR = os.path.join(BASE_DIR, "Analysis", "Cleaned_Data")
os.makedirs(CLEAN_DIR, exist_ok=True)


def load_and_standardize(path: str, group_label: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    out = pd.DataFrame()
    out["Respondent_ID"] = [
        f"{'EXP' if group_label == 'AI_Disclosed' else 'CTL'}_{i+1:02d}"
        for i in range(len(df))
    ]
    out["Timestamp"] = df["Timestamp"].astype(str).str.strip()
    out["Group"] = group_label
    out["Group_Code"] = 1 if group_label == "AI_Disclosed" else 0
    out["Consent"] = df.iloc[:, 1].astype(str).str.strip()
    out["Lives_in_AA"] = df.iloc[:, 2].astype(str).str.strip()
    out["Gender"] = df.iloc[:, 3].astype(str).str.strip()
    out["Age_Group"] = df.iloc[:, 4].astype(str).str.strip()
    out["Social_Media_Ad_Freq"] = df.iloc[:, 5].astype(str).str.strip()

    if group_label == "AI_Disclosed":
        out["AI_Ad_Freq"] = df.iloc[:, 6].astype(str).str.strip()
        att_idx, real_idx, clar_idx, trust_idx = 7, 8, 9, 10
        out["AI_Disclosure_Trust_Impact"] = df.iloc[:, 11].astype(str).str.strip()
        purch_idx, rec_idx = 12, 13
    else:
        out["AI_Ad_Freq"] = np.nan
        att_idx, real_idx, clar_idx, trust_idx = 6, 7, 8, 9
        out["AI_Disclosure_Trust_Impact"] = np.nan
        purch_idx, rec_idx = 10, 11

    # Standardize known typos / casing inconsistencies
    out["Ad_Attractiveness"] = (
        df.iloc[:, att_idx].astype(str).str.strip().replace({"Attract": "Attractive"})
    )
    out["Ad_Realism"] = (
        df.iloc[:, real_idx]
        .astype(str)
        .str.strip()
        .replace({"slightly realistic": "Slightly realistic"})
    )
    out["Product_Clarity"] = df.iloc[:, clar_idx].astype(str).str.strip()
    out["Ad_Trustworthiness"] = df.iloc[:, trust_idx].astype(str).str.strip()
    out["Purchase_Intention"] = df.iloc[:, purch_idx].astype(str).str.strip()
    out["Recommend_Intention"] = df.iloc[:, rec_idx].astype(str).str.strip()

    return out


def encode_variables(df: pd.DataFrame) -> pd.DataFrame:
    likert_agree = {
        "Strongly disagree": 1,
        "Disagree": 2,
        "Neither agree nor disagree": 3,
        "Agree": 4,
        "Strongly agree": 5,
    }
    likert_freq = {
        "Never": 1,
        "Rarely": 2,
        "Sometimes": 3,
        "Frequently": 4,
        "Very frequently": 5,
    }
    likert_att = {
        "Not attractive at all": 1,
        "Slightly attractive": 2,
        "Moderately attractive": 3,
        "Attractive": 4,
        "Very attractive": 5,
    }
    likert_real = {
        "Not realistic at all": 1,
        "Slightly realistic": 2,
        "Moderately realistic": 3,
        "Realistic": 4,
        "Very realistic": 5,
    }
    likert_clar = {
        "Not clear at all": 1,
        "Slightly clear": 2,
        "Moderately clear": 3,
        "Clear": 4,
        "Very clear": 5,
    }
    impact_map = {
        "No it is not affected": 0,
        "Moderately affected": 1,
        "Yes it affected it": 2,
    }

    df = df.copy()
    df["Gender_Code"] = df["Gender"].map({"Female": 0, "Male": 1})
    df["Lives_in_AA_Code"] = df["Lives_in_AA"].map({"No": 0, "Yes": 1})
    df["Social_Media_Ad_Freq_Num"] = df["Social_Media_Ad_Freq"].map(likert_freq)
    df["AI_Ad_Freq_Num"] = df["AI_Ad_Freq"].map(likert_freq)
    df["Ad_Attractiveness_Num"] = df["Ad_Attractiveness"].map(likert_att)
    df["Ad_Realism_Num"] = df["Ad_Realism"].map(likert_real)
    df["Product_Clarity_Num"] = df["Product_Clarity"].map(likert_clar)
    df["Ad_Trustworthiness_Num"] = df["Ad_Trustworthiness"].map(likert_agree)
    df["AI_Disclosure_Trust_Impact_Code"] = df["AI_Disclosure_Trust_Impact"].map(
        impact_map
    )
    df["Purchase_Intention_Num"] = df["Purchase_Intention"].map(likert_agree)
    df["Recommend_Intention_Num"] = df["Recommend_Intention"].map(likert_agree)

    # Composite indices (mean of constituent items)
    df["Ad_Perception_Index"] = df[
        ["Ad_Attractiveness_Num", "Ad_Realism_Num", "Product_Clarity_Num"]
    ].mean(axis=1)
    df["Behavioral_Intention_Index"] = df[
        ["Purchase_Intention_Num", "Recommend_Intention_Num"]
    ].mean(axis=1)

    return df


def main():
    df_no = load_and_standardize(RAW_NO_PATH, "Non_Disclosed")
    df_ai = load_and_standardize(RAW_AI_PATH, "AI_Disclosed")
    df_all = pd.concat([df_no, df_ai], ignore_index=True)
    df_all = encode_variables(df_all)

    # Verify no unexpected NaNs in shared numeric columns
    shared_num_cols = [
        "Gender_Code",
        "Lives_in_AA_Code",
        "Social_Media_Ad_Freq_Num",
        "Ad_Attractiveness_Num",
        "Ad_Realism_Num",
        "Product_Clarity_Num",
        "Ad_Trustworthiness_Num",
        "Purchase_Intention_Num",
        "Recommend_Intention_Num",
    ]
    assert df_all[shared_num_cols].isnull().sum().sum() == 0, "Unmapped values found!"

    # Primary analytic sample: Addis Ababa residents (inclusion criterion)
    df_aa = df_all[df_all["Lives_in_AA"] == "Yes"].reset_index(drop=True)

    # Save CSV and Excel
    all_csv = os.path.join(CLEAN_DIR, "cleaned_dataset_all_responses.csv")
    all_xlsx = os.path.join(CLEAN_DIR, "cleaned_dataset_all_responses.xlsx")
    aa_csv = os.path.join(CLEAN_DIR, "cleaned_dataset_addis_ababa.csv")
    aa_xlsx = os.path.join(CLEAN_DIR, "cleaned_dataset_addis_ababa.xlsx")

    df_all.to_csv(all_csv, index=False)
    df_all.to_excel(all_xlsx, index=False, sheet_name="All_Responses_N66")
    df_aa.to_csv(aa_csv, index=False)
    df_aa.to_excel(aa_xlsx, index=False, sheet_name="AA_Residents_N60")

    print(f"Saved full dataset: {len(df_all)} rows -> {all_csv}")
    print(f"Saved AA resident dataset: {len(df_aa)} rows -> {aa_csv}")
    print(df_aa["Group"].value_counts())


if __name__ == "__main__":
    main()
