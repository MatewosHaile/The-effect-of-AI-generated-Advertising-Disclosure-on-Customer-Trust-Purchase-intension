"""
03_visualizations.py
Generates publication-quality charts in Analysis/Charts and Graphs/
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CLEAN_DIR = os.path.join(BASE_DIR, "Analysis", "Cleaned_Data")
CHART_DIR = os.path.join(BASE_DIR, "Analysis", "Charts and Graphs")
os.makedirs(CHART_DIR, exist_ok=True)

sns.set_theme(style="whitegrid", font_scale=1.05)
PALETTE = {"Non_Disclosed": "#2B5B84", "AI_Disclosed": "#D95F02"}
LABELS = {"Non_Disclosed": "Control (Non-Disclosed, n=36)", "AI_Disclosed": "Experimental (AI-Disclosed, n=24)"}

df_aa = pd.read_csv(os.path.join(CLEAN_DIR, "cleaned_dataset_addis_ababa.csv"))
df_all = pd.read_csv(os.path.join(CLEAN_DIR, "cleaned_dataset_all_responses.csv"))


def chart_01_demographics():
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))

    # Panel A: Residency screening (N=66)
    res_counts = df_all.groupby(["Group", "Lives_in_AA"]).size().unstack(fill_value=0)[["Yes", "No"]]
    res_counts.index = ["Experimental\n(AI-Disclosed)", "Control\n(Non-Disclosed)"]
    res_counts.plot(kind="bar", stacked=True, ax=axes[0], color=["#2CA02C", "#D62728"], edgecolor="white")
    axes[0].set_title("A. Addis Ababa Residency Screening (N=66)", fontweight="bold")
    axes[0].set_ylabel("Number of Respondents")
    axes[0].set_xticklabels(axes[0].get_xticklabels(), rotation=0)
    axes[0].legend(title="Lives in Addis Ababa", loc="upper left")
    for c in axes[0].containers:
        axes[0].bar_label(c, label_type="center", color="white", fontweight="bold", fontsize=9)

    # Panel B: Gender by Group (N=60)
    gen_counts = df_aa.groupby(["Group", "Gender"]).size().unstack(fill_value=0)[["Female", "Male"]]
    gen_counts.index = ["Experimental\n(n=24)", "Control\n(n=36)"]
    gen_counts.plot(kind="bar", ax=axes[1], color=["#7570B3", "#1B9E77"], edgecolor="white")
    axes[1].set_title("B. Gender Distribution by Group (N=60)", fontweight="bold")
    axes[1].set_ylabel("Number of Respondents")
    axes[1].set_xticklabels(axes[1].get_xticklabels(), rotation=0)
    axes[1].legend(title="Gender")
    for c in axes[1].containers:
        axes[1].bar_label(c, padding=2, fontsize=9)

    # Panel C: Age Group (N=60)
    age_counts = df_aa["Age_Group"].value_counts()
    axes[2].pie(
        age_counts.values,
        labels=[f"{k}\n(n={v}, {v/len(df_aa)*100:.1f}%)" for k, v in age_counts.items()],
        colors=["#4C72B0", "#DD8452"],
        startangle=90,
        wedgeprops={"edgecolor": "white", "linewidth": 1.5},
    )
    axes[2].set_title("C. Age Group Distribution (N=60)", fontweight="bold")

    plt.suptitle("Sample Composition and Demographic Profile", fontsize=13, fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, "01_sample_composition_and_demographics.png"), dpi=300, bbox_inches="tight")
    plt.close()


def chart_02_social_media_frequency():
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))
    freq_order = ["Rarely", "Sometimes", "Frequently", "Very frequently"]

    # Panel A: Social Media Ad Frequency by Group (N=60)
    ct = pd.crosstab(df_aa["Social_Media_Ad_Freq"], df_aa["Group"], normalize="columns") * 100
    ct = ct.reindex(freq_order).fillna(0)
    ct = ct[["Non_Disclosed", "AI_Disclosed"]]
    ct.columns = ["Control (n=36)", "Experimental (n=24)"]
    ct.plot(kind="bar", ax=axes[0], color=[PALETTE["Non_Disclosed"], PALETTE["AI_Disclosed"]], edgecolor="white")
    axes[0].set_title("A. Social Media Ad Encounter Frequency (N=60)", fontweight="bold")
    axes[0].set_ylabel("Percentage of Group (%)")
    axes[0].set_xlabel("")
    axes[0].set_ylim(0, 75)
    axes[0].set_xticklabels(axes[0].get_xticklabels(), rotation=15)
    for c in axes[0].containers:
        axes[0].bar_label(c, fmt="%.1f%%", padding=2, fontsize=8)

    # Panel B: AI Ad Encounter Frequency in Experimental Group (n=24)
    exp = df_aa[df_aa["Group"] == "AI_Disclosed"]
    ai_vc = exp["AI_Ad_Freq"].value_counts().reindex(["Sometimes", "Frequently", "Very frequently"]).fillna(0)
    ai_pct = ai_vc / len(exp) * 100
    bars = axes[1].bar(ai_pct.index, ai_pct.values, color="#D95F02", edgecolor="white", width=0.55)
    axes[1].set_title("B. AI-Generated Ad Encounter Frequency (Exp., n=24)", fontweight="bold")
    axes[1].set_ylabel("Percentage of Experimental Group (%)")
    axes[1].set_ylim(0, 65)
    for bar, cnt in zip(bars, ai_vc.values):
        axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.5, f"{bar.get_height():.1f}%\n(n={int(cnt)})", ha="center", va="bottom", fontsize=9)

    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, "02_social_media_and_ai_ad_frequency.png"), dpi=300, bbox_inches="tight")
    plt.close()


def chart_03_ad_perception_comparison():
    vars_info = [
        ("Ad_Attractiveness_Num", "Ad Attractiveness"),
        ("Ad_Realism_Num", "Ad Realism"),
        ("Product_Clarity_Num", "Product Clarity"),
    ]
    _plot_grouped_means(
        vars_info,
        "Ad Perception Ratings by Disclosure Condition (N=60)",
        "03_ad_perception_comparison.png",
    )


def chart_04_trust_and_intentions_comparison():
    vars_info = [
        ("Ad_Trustworthiness_Num", "Ad Trustworthiness"),
        ("Purchase_Intention_Num", "Purchase Intention"),
        ("Recommend_Intention_Num", "Recommendation Intention"),
    ]
    _plot_grouped_means(
        vars_info,
        "Consumer Trust & Behavioral Intentions by Disclosure Condition (N=60)",
        "04_trust_and_intentions_comparison.png",
        annotate_p=True,
    )


def _plot_grouped_means(vars_info, title, filename, annotate_p=False):
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    x = np.arange(len(vars_info))
    width = 0.34

    ctrl = df_aa[df_aa["Group"] == "Non_Disclosed"]
    exp = df_aa[df_aa["Group"] == "AI_Disclosed"]

    ctrl_means = [ctrl[v].mean() for v, _ in vars_info]
    exp_means = [exp[v].mean() for v, _ in vars_info]
    ctrl_ci = [1.96 * ctrl[v].std(ddof=1) / np.sqrt(len(ctrl)) for v, _ in vars_info]
    exp_ci = [1.96 * exp[v].std(ddof=1) / np.sqrt(len(exp)) for v, _ in vars_info]

    b1 = ax.bar(x - width/2, ctrl_means, width, yerr=ctrl_ci, capsize=5, label=LABELS["Non_Disclosed"], color=PALETTE["Non_Disclosed"], edgecolor="white")
    b2 = ax.bar(x + width/2, exp_means, width, yerr=exp_ci, capsize=5, label=LABELS["AI_Disclosed"], color=PALETTE["AI_Disclosed"], edgecolor="white")

    ax.set_ylabel("Mean Score (1–5 Likert Scale, ±95% CI)")
    ax.set_title(title, fontweight="bold", pad=14)
    ax.set_xticks(x)
    ax.set_xticklabels([lbl for _, lbl in vars_info], fontweight="bold")
    ax.set_ylim(1, 5.0)
    ax.axhline(3.0, color="gray", linestyle="--", linewidth=0.9, alpha=0.7, label="Neutral Midpoint (3.0)")
    ax.legend(loc="upper right", frameon=True)

    for bar, ci in zip(b1, ctrl_ci):
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + ci + 0.05, f"{h:.2f}", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=PALETTE["Non_Disclosed"])
    for bar, ci in zip(b2, exp_ci):
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + ci + 0.05, f"{h:.2f}", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=PALETTE["AI_Disclosed"])

    if annotate_p:
        for i, (col, _) in enumerate(vars_info):
            _, p_mw = stats.mannwhitneyu(exp[col], ctrl[col], alternative="two-sided")
            sig = "**" if p_mw < 0.01 else ("*" if p_mw < 0.05 else "ns")
            top = max(ctrl_means[i] + ctrl_ci[i], exp_means[i] + exp_ci[i]) + 0.30
            ax.plot([x[i] - width/2, x[i] + width/2], [top, top], color="black", lw=1.1)
            ax.text(x[i], top + 0.05, f"p = {p_mw:.4f} ({sig})", ha="center", va="bottom", fontsize=9, fontweight="bold")

    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, filename), dpi=300, bbox_inches="tight")
    plt.close()


def chart_05_likert_distributions():
    items = [
        ("Ad_Trustworthiness", "Ad Trustworthiness"),
        ("Purchase_Intention", "Purchase Intention"),
        ("Recommend_Intention", "Recommendation Intention"),
    ]
    order = ["Strongly disagree", "Disagree", "Neither agree nor disagree", "Agree", "Strongly agree"]
    colors = ["#B2182B", "#EF8A62", "#D9D9D9", "#67A9CF", "#2166AC"]

    fig, axes = plt.subplots(3, 1, figsize=(10.5, 8.2), sharex=True)
    for ax, (col, title) in zip(axes, items):
        ct = pd.crosstab(df_aa["Group"], df_aa[col], normalize="index") * 100
        ct = ct.reindex(index=["Non_Disclosed", "AI_Disclosed"], columns=order, fill_value=0)
        ct.index = ["Control (Non-Disclosed, n=36)", "Experimental (AI-Disclosed, n=24)"]
        ct.plot(kind="barh", stacked=True, ax=ax, color=colors, edgecolor="white", width=0.58)
        ax.set_title(title, fontweight="bold", loc="left")
        ax.set_xlim(0, 100)
        ax.legend().set_visible(False)
        for c in ax.containers:
            labels = [f"{v:.0f}%" if v >= 7 else "" for v in c.datavalues]
            ax.bar_label(c, labels=labels, label_type="center", fontsize=8.5, fontweight="bold", color="black")

    axes[-1].set_xlabel("Percentage of Respondents (%)")
    handles, lbls = axes[0].get_legend_handles_labels()
    fig.legend(handles, lbls, loc="upper center", bbox_to_anchor=(0.5, 0.98), ncol=5, frameon=True, fontsize=9)
    plt.suptitle("Likert-Scale Response Distributions by Experimental Condition (N=60)", fontsize=13, fontweight="bold", y=1.03)
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, "05_likert_distribution_outcomes.png"), dpi=300, bbox_inches="tight")
    plt.close()


def chart_06_ai_disclosure_trust_impact():
    exp = df_aa[df_aa["Group"] == "AI_Disclosed"]
    order = ["Yes it affected it", "Moderately affected", "No it is not affected"]
    vc = exp["AI_Disclosure_Trust_Impact"].value_counts().reindex(order).fillna(0)

    fig, ax = plt.subplots(figsize=(7.5, 5.0))
    colors = ["#D95F02", "#E6AB02", "#1B9E77"]
    wedges, texts, autotexts = ax.pie(
        vc.values,
        labels=[f"{k}\n(n={int(v)})" for k, v in vc.items()],
        autopct="%1.1f%%",
        startangle=140,
        colors=colors,
        wedgeprops={"edgecolor": "white", "linewidth": 2},
        textprops={"fontsize": 10},
    )
    for at in autotexts:
        at.set_fontweight("bold")
        at.set_color("white")
    ax.set_title("Perceived Impact of AI Disclosure on Product Trust\n(Experimental Group, n=24 Addis Ababa Residents)", fontweight="bold", pad=12)
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, "06_ai_disclosure_trust_impact.png"), dpi=300, bbox_inches="tight")
    plt.close()


def chart_07_correlation_heatmap():
    cols = [
        "Social_Media_Ad_Freq_Num",
        "Ad_Attractiveness_Num",
        "Ad_Realism_Num",
        "Product_Clarity_Num",
        "Ad_Trustworthiness_Num",
        "Purchase_Intention_Num",
        "Recommend_Intention_Num",
    ]
    pretty = [
        "Social Media Ad Freq",
        "Ad Attractiveness",
        "Ad Realism",
        "Product Clarity",
        "Ad Trustworthiness",
        "Purchase Intention",
        "Recommend Intention",
    ]
    corr = df_aa[cols].corr(method="spearman")
    corr.index = pretty
    corr.columns = pretty

    fig, ax = plt.subplots(figsize=(8.8, 7.2))
    mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt=".2f",
        cmap="RdBu_r",
        vmin=-1,
        vmax=1,
        center=0,
        square=True,
        linewidths=0.8,
        cbar_kws={"shrink": 0.8, "label": "Spearman's rho"},
        ax=ax,
    )
    ax.set_title("Spearman Rank Correlation Matrix (N=60 Addis Ababa Residents)", fontweight="bold", pad=14)
    plt.xticks(rotation=30, ha="right")
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, "07_correlation_heatmap.png"), dpi=300, bbox_inches="tight")
    plt.close()


def chart_08_boxplots():
    melt_df = df_aa.melt(
        id_vars=["Group"],
        value_vars=["Ad_Trustworthiness_Num", "Purchase_Intention_Num", "Recommend_Intention_Num"],
        var_name="Outcome",
        value_name="Score",
    )
    melt_df["Outcome"] = melt_df["Outcome"].replace({
        "Ad_Trustworthiness_Num": "Ad Trustworthiness",
        "Purchase_Intention_Num": "Purchase Intention",
        "Recommend_Intention_Num": "Recommendation Intention",
    })
    melt_df["Group_Label"] = melt_df["Group"].map({"Non_Disclosed": "Control (Non-Disclosed)", "AI_Disclosed": "Experimental (AI-Disclosed)"})

    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    sns.boxplot(
        data=melt_df,
        x="Outcome",
        y="Score",
        hue="Group_Label",
        palette={"Control (Non-Disclosed)": PALETTE["Non_Disclosed"], "Experimental (AI-Disclosed)": PALETTE["AI_Disclosed"]},
        width=0.55,
        showmeans=True,
        meanprops={"marker": "D", "markerfacecolor": "white", "markeredgecolor": "black", "markersize": 6},
        ax=ax,
    )
    ax.set_title("Distribution of Trust and Behavioral Intentions by Group (N=60)\n(Diamonds indicate group means; horizontal lines indicate medians)", fontweight="bold", pad=12)
    ax.set_xlabel("")
    ax.set_ylabel("Likert Score (1 = Strongly Disagree, 5 = Strongly Agree)")
    ax.set_ylim(0.7, 5.4)
    ax.legend(title="Condition", loc="lower left")
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, "08_boxplot_trust_purchase_by_group.png"), dpi=300, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    chart_01_demographics()
    chart_02_social_media_frequency()
    chart_03_ad_perception_comparison()
    chart_04_trust_and_intentions_comparison()
    chart_05_likert_distributions()
    chart_06_ai_disclosure_trust_impact()
    chart_07_correlation_heatmap()
    chart_08_boxplots()
    print(f"All 8 charts saved to {CHART_DIR}")
