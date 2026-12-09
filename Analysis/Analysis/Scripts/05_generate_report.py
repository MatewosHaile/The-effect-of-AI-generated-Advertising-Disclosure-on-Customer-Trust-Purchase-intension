"""
05_generate_report.py
Generates Analysis/Data_Analysis_Report.docx with all 12 required sections,
styled academic tables, embedded charts, and actual verified statistics.
"""

import os
import pandas as pd
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ANALYSIS_DIR = os.path.join(BASE_DIR, "Analysis")
CHART_DIR = os.path.join(ANALYSIS_DIR, "Charts and Graphs")
DESC_DIR = os.path.join(ANALYSIS_DIR, "Descriptive Statistics")
STAT_DIR = os.path.join(ANALYSIS_DIR, "Statistical Tests")
OUT_DOCX = os.path.join(ANALYSIS_DIR, "Data_Analysis_Report.docx")


def set_cell_shading(cell, fill_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def add_styled_table(doc, headers, rows, col_widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header
    hdr_cells = table.rows[0].cells
    for j, h in enumerate(headers):
        hdr_cells[j].text = str(h)
        set_cell_shading(hdr_cells[j], "1F4E79")
        p = hdr_cells[j].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.runs[0]
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
        run.font.size = Pt(9.5)

    # Data rows
    for i, row_data in enumerate(rows):
        row_cells = table.rows[i + 1].cells
        bg = "F2F6FA" if i % 2 == 1 else "FFFFFF"
        is_total = str(row_data[0]).strip() == "Total"
        for j, val in enumerate(row_data):
            row_cells[j].text = str(val)
            set_cell_shading(row_cells[j], "E6EEF5" if is_total else bg)
            p = row_cells[j].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
            run = p.runs[0]
            run.font.size = Pt(9)
            if is_total:
                run.bold = True

    if col_widths:
        for row in table.rows:
            for j, w in enumerate(col_widths):
                row.cells[j].width = Inches(w)
    doc.add_paragraph()
    return table


def add_figure(doc, img_name, caption, width_in=6.2):
    path = os.path.join(CHART_DIR, img_name)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Inches(width_in))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = cap.add_run(caption)
    r.italic = True
    r.font.size = Pt(9.5)
    r.font.color.rgb = RGBColor(70, 70, 70)


def main():
    doc = Document()

    # Page margins & default font
    for section in doc.sections:
        section.top_margin = Inches(0.9)
        section.bottom_margin = Inches(0.9)
        section.left_margin = Inches(0.95)
        section.right_margin = Inches(0.95)

    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Calibri"
    normal_style.font.size = Pt(11)
    normal_style.paragraph_format.space_after = Pt(6)
    normal_style.paragraph_format.line_spacing = 1.15

    # Title Block
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    t_run = title_p.add_run(
        "DATA ANALYSIS REPORT\n"
        "The Effect of AI-Generated Advertising Disclosure on Consumer Trust and Purchase Intention: "
        "An Experimental Study in Addis Ababa, Ethiopia"
    )
    t_run.bold = True
    t_run.font.size = Pt(15)
    t_run.font.color.rgb = RGBColor(31, 78, 121)

    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    s_run = sub_p.add_run(
        "Addis Ababa University | College of Natural and Computational Sciences | "
        "Department of Information Systems\nDecember 2026"
    )
    s_run.font.size = Pt(10.5)
    s_run.font.color.rgb = RGBColor(80, 80, 80)

    doc.add_paragraph()

    # 1. Introduction to the Analysis
    doc.add_heading("1. Introduction to the Analysis", level=1)
    doc.add_paragraph(
        "This report presents the complete statistical analysis of primary experimental survey data collected "
        "for the research project titled \"The Effect of AI-Generated Advertising Disclosure on Consumer Trust and "
        "Purchase Intention: An Experimental Study in Addis Ababa, Ethiopia.\" The general objective of the study "
        "is to examine whether explicitly disclosing that social media advertisements were created with the "
        "assistance of artificial intelligence (AI) affects consumer trust and purchase intention among residents "
        "of Addis Ababa."
    )
    doc.add_paragraph(
        "Specifically, the study addresses two research questions and three specific objectives:\n"
        "• Research Question 1 (RQ1): Does AI-generated advertising disclosure significantly affect consumer trust "
        "and purchase intention among consumers in Addis Ababa? (Specific Objectives 1 and 2).\n"
        "• Research Question 2 (RQ2): Does the effect of AI-generated advertising disclosure on consumer trust "
        "and purchase intention differ across product types? (Specific Objective 3)."
    )
    doc.add_paragraph(
        "Consistent with the research proposal (Section 2 and Section 4.2), Consumer Trust (Ad Trustworthiness) "
        "and Purchase Intention are defined as the two primary outcomes of the study. Recommendation Intention, "
        "along with post-exposure Ad Attractiveness, Ad Realism, and Product Clarity, are treated as secondary "
        "or exploratory outcomes. As detailed in Section 2 and Section 12, RQ2 (product-type moderation) cannot "
        "be tested statistically because the administered forms recorded aggregate ratings across the three "
        "advertised products rather than separate per-product items."
    )

    # 2. Description of the Collected Dataset
    doc.add_heading("2. Description of the Collected Dataset", level=1)
    doc.add_paragraph(
        "Primary data were collected electronically via two parallel Google Forms instruments between December 8 "
        "and December 9, 2026:\n"
        "• Control Group (Non-Disclosed; raw file: docs/non-disclosed): 38 responses across 12 variables. "
        "Participants viewed advertisements for three products—(1) a crunchy snack, (2) Olay Super Cream with "
        "SPF 30 Sunscreen, and (3) wireless ear-buds—without being informed that AI was involved.\n"
        "• Experimental Group (AI-Disclosed; raw file: docs/ai disclosed): 28 responses across 14 variables. "
        "Participants viewed the identical product descriptions and advertisements accompanied by an explicit "
        "statement that the advertisements were created with AI assistance. The experimental form also included "
        "two group-specific items: frequency of encountering AI-generated ads on social media, and whether "
        "knowing AI was used affected product trust."
    )
    doc.add_paragraph(
        "In total, 66 raw responses were collected (100% consented to voluntary participation), aligning with the "
        "research proposal's target sample size of 60–100 participants. Notably, while the research proposal "
        "(Section 5.1) planned random assignment of participants to the two groups, neither the questionnaire "
        "instruments nor the collected datasets document an actual randomization mechanism or allocation log "
        "assigning respondents between the two separate Google Forms. Consequently, this study is analyzed as a "
        "quasi-experimental two-group comparison, and observed differences between groups are interpreted as "
        "associations rather than definitive proof of causation."
    )

    # 3. Data Cleaning and Preparation
    doc.add_heading("3. Data Cleaning and Preparation", level=1)
    doc.add_paragraph(
        "All data preparation was executed reproducibly in Python (01_data_cleaning.py), preserving the original "
        "raw files unmodified. The following steps were performed and documented in Data_Cleaning_Log.md:"
    )
    doc.add_paragraph(
        "1. Missing Values and Consent: Zero missing values were detected across all columns in both files. "
        "All 66 respondents (100.0%) selected \"Yes i do\" for informed consent.\n"
        "2. Duplicate Check: Zero exact duplicates were found. One pair of Control rows (CTL_24 and CTL_35) "
        "shared identical answers across non-timestamp columns but were submitted 14 hours and 23 minutes apart "
        "with common modal responses; both were retained.\n"
        "3. Text Standardization: Corrected two truncated entries of \"Attract\" to \"Attractive\" in the Control "
        "group's attractiveness item, and standardized lowercase \"slightly realistic\" to \"Slightly realistic\" "
        "across both groups.\n"
        "4. Residency Inclusion Screening: Because the study's target population is residents of Addis Ababa, "
        "6 respondents who answered \"No\" to \"Do you currently live in addis ababa\" (2 Control, 4 Experimental) "
        "were excluded from the primary analytic sample, yielding N = 60 Addis Ababa residents (n = 36 Control, "
        "n = 24 Experimental). A full-sample dataset (N = 66) was also retained for sensitivity verification.\n"
        "5. Scale Encoding: All 5-point Likert items were numerically encoded from 1 (lowest/Strongly disagree) "
        "to 5 (highest/Strongly agree). Composite indices were computed for Ad Perception (mean of Attractiveness, "
        "Realism, and Product Clarity) and Behavioral Intention (mean of Purchase and Recommendation Intention)."
    )

    # 4. Respondent Demographic Analysis
    doc.add_heading("4. Respondent Demographic Analysis", level=1)
    doc.add_paragraph(
        "Table 1 summarizes the demographic profile and social media advertising exposure of the primary analytic "
        "sample (N = 60 Addis Ababa residents). Gender was balanced overall (55.0% Female, 45.0% Male) and did not "
        "differ significantly between Control (58.3% Female) and Experimental (50.0% Female) groups "
        "(Chi-square = 0.1375, df = 1, p = 0.7108). Age was heavily concentrated among young adults aged 18–24 "
        "years (95.0% overall: 91.7% Control, 100.0% Experimental), with only 3 respondents (5.0%) aged 24–30 years. "
        "Social media advertising exposure was high in both groups: 73.3% overall encountered social media ads "
        "\"Frequently\" (48.3%) or \"Very frequently\" (25.0%)."
    )

    demo_rows = [
        ["Gender: Female", "21 (58.3%)", "12 (50.0%)", "33 (55.0%)"],
        ["Gender: Male", "15 (41.7%)", "12 (50.0%)", "27 (45.0%)"],
        ["Age: 18–24 years old", "33 (91.7%)", "24 (100.0%)", "57 (95.0%)"],
        ["Age: 24–30 years old", "3 (8.3%)", "0 (0.0%)", "3 (5.0%)"],
        ["Social Media Ads: Rarely", "0 (0.0%)", "1 (4.2%)", "1 (1.7%)"],
        ["Social Media Ads: Sometimes", "11 (30.6%)", "4 (16.7%)", "15 (25.0%)"],
        ["Social Media Ads: Frequently", "13 (36.1%)", "16 (66.7%)", "29 (48.3%)"],
        ["Social Media Ads: Very frequently", "12 (33.3%)", "3 (12.5%)", "15 (25.0%)"],
        ["Total", "36 (100.0%)", "24 (100.0%)", "60 (100.0%)"],
    ]
    add_styled_table(
        doc,
        ["Demographic / Baseline Characteristic", "Control (n=36)", "Experimental (n=24)", "Total (N=60)"],
        demo_rows,
        [2.6, 1.3, 1.4, 1.2],
    )

    # 5. Descriptive Statistical Findings
    doc.add_heading("5. Descriptive Statistical Findings", level=1)
    doc.add_paragraph(
        "Table 2 reports the descriptive statistics (Mean, SD, Median, IQR, Min, Max) for all numeric Likert "
        "scales across the overall Addis Ababa sample (N = 60) and by experimental condition. Full frequency "
        "distributions are provided in Analysis/Descriptive Statistics/Frequency_Tables.xlsx."
    )

    desc_rows = [
        ["Social Media Ad Freq (1–5)", "3.97 (0.76)", "4.03 (0.81) | Med 4.0", "3.88 (0.68) | Med 4.0"],
        ["Ad Attractiveness (1–5)", "3.25 (1.02)", "3.44 (0.97) | Med 3.0", "2.96 (1.04) | Med 3.0"],
        ["Ad Realism (1–5)", "2.77 (1.03)", "2.94 (1.01) | Med 3.0", "2.50 (1.02) | Med 2.5"],
        ["Product Clarity (1–5)", "3.47 (1.02)", "3.47 (1.03) | Med 4.0", "3.46 (1.02) | Med 4.0"],
        ["Ad Trustworthiness (1–5)", "3.20 (0.88)", "3.44 (0.81) | Med 3.5", "2.83 (0.87) | Med 3.0"],
        ["Purchase Intention (1–5)", "3.42 (0.91)", "3.67 (0.86) | Med 4.0", "3.04 (0.86) | Med 3.0"],
        ["Recommendation Intention (1–5)", "3.13 (0.93)", "3.36 (0.93) | Med 3.0", "2.79 (0.83) | Med 3.0"],
        ["Ad Perception Index (1–5)", "3.16 (0.86)", "3.29 (0.83) | Med 3.17", "2.97 (0.88) | Med 3.0"],
        ["Behavioral Intention Index (1–5)", "3.28 (0.87)", "3.51 (0.83) | Med 3.5", "2.92 (0.82) | Med 3.0"],
    ]
    add_styled_table(
        doc,
        ["Variable", "Overall (N=60) M (SD)", "Control (n=36) M (SD)", "Experimental (n=24) M (SD)"],
        desc_rows,
        [2.1, 1.4, 1.5, 1.5],
    )
    doc.add_paragraph(
        "Key descriptive patterns emerge:\n"
        "• Baseline Exposure & Post-Exposure Product Clarity: Both groups reported high baseline social media ad "
        "exposure (4.03 vs. 3.88). On the post-exposure comprehension item, there was no statistically detectable "
        "difference in product clarity between the control and experimental groups (3.47 vs. 3.46, U = 426.5, "
        "p = 0.9360). However, this result should not be interpreted as proof that the two conditions are equivalent.\n"
        "• Lower Trust & Intentions in the AI-Disclosed Group: Control participants rated Ad Trustworthiness above the "
        "neutral midpoint (M = 3.44, with 50.0% agreeing/strongly agreeing), whereas Experimental participants "
        "rated it below neutral (M = 2.83, with 45.8% disagreeing and only 29.2% agreeing). Similarly, Purchase "
        "Intention averaged 3.67 in Control (63.9% agree/strongly agree) versus 3.04 in Experimental (29.2% "
        "agree/strongly agree), and Recommendation Intention (secondary outcome) averaged 3.36 versus 2.79.\n"
        "• Self-Reported Disclosure Impact (Experimental Group, n = 24): When asked directly whether knowing AI "
        "was used affected their product trust, 37.5% (n = 9) answered \"Yes it affected it\", 25.0% (n = 6) "
        "answered \"Moderately affected\", and 37.5% (n = 9) answered \"No it is not affected\"."
    )

    # 6. Charts and Visualizations
    doc.add_heading("6. Charts and Visualizations", level=1)
    doc.add_paragraph(
        "The following figures illustrate the demographic composition, group mean differences with 95% confidence "
        "intervals, Likert response distributions, and correlation structure of the dataset."
    )
    add_figure(doc, "01_sample_composition_and_demographics.png",
               "Figure 1: Sample residency screening (N=66), gender balance, and age distribution (N=60).")
    add_figure(doc, "04_trust_and_intentions_comparison.png",
               "Figure 2: Comparison of Ad Trustworthiness (primary), Purchase Intention (primary), and Recommendation Intention (secondary) by condition (N=60). "
               "Note: Chart annotations show unadjusted Mann–Whitney p-values; both primary outcomes remain significant at alpha = 0.05 after Holm–Bonferroni correction (m = 2).")
    add_figure(doc, "05_likert_distribution_outcomes.png",
               "Figure 3: Stacked percentage distributions of Likert responses for Trust, Purchase, and Recommendation Intentions.")
    add_figure(doc, "06_ai_disclosure_trust_impact.png",
               "Figure 4: Self-reported impact of AI disclosure on product trust within the Experimental group (n=24).",
               width_in=5.0)
    add_figure(doc, "07_correlation_heatmap.png",
               "Figure 5: Spearman rank-order correlation heatmap across ordinal variables (N=60).",
               width_in=5.5)

    # 7. Correlation Analysis
    doc.add_heading("7. Correlation Analysis", level=1)
    doc.add_paragraph(
        "Because the questionnaire items are 5-point ordinal Likert scales and violate univariate normality "
        "(Shapiro–Wilk p < 0.05), Spearman's rank-order correlation (rho) was selected as the primary correlation "
        "metric (N = 60). Note that correlation measures association and does not establish causation."
    )

    corr_rows = [
        ["Ad Trustworthiness", "Purchase Intention", "0.7809", "< 0.0001", "Strong positive"],
        ["Purchase Intention", "Recommend Intention", "0.7873", "< 0.0001", "Strong positive"],
        ["Ad Trustworthiness", "Recommend Intention", "0.6724", "< 0.0001", "Strong positive"],
        ["Ad Attractiveness", "Ad Realism", "0.6447", "< 0.0001", "Moderate-to-strong positive"],
        ["Ad Attractiveness", "Product Clarity", "0.6055", "< 0.0001", "Moderate-to-strong positive"],
        ["Ad Attractiveness", "Purchase Intention", "0.4859", "0.0001", "Moderate positive"],
        ["Ad Realism", "Ad Trustworthiness", "0.4526", "0.0003", "Moderate positive"],
        ["Ad Realism", "Purchase Intention", "0.4062", "0.0013", "Moderate positive"],
        ["Product Clarity", "Purchase Intention", "0.4095", "0.0012", "Moderate positive"],
        ["Social Media Ad Freq", "Ad Trustworthiness", "-0.0469", "0.7220", "No significant correlation"],
    ]
    add_styled_table(
        doc,
        ["Variable 1", "Variable 2", "Spearman rho", "p-value", "Interpretation (N=60)"],
        corr_rows,
        [1.5, 1.5, 1.0, 1.0, 1.5],
    )

    doc.add_paragraph(
        "Subgroup and Partial Correlation Analysis: Because overall correlations across N = 60 could partly "
        "reflect between-group mean differences, Spearman correlations were computed separately within the Control "
        "(n = 36) and Experimental (n = 24) groups, alongside partial Spearman correlations controlling for "
        "experimental condition (Group_Code, N = 60, df = 57). For reproducibility, partial Spearman correlations "
        "were computed by rank-transforming each variable (scipy.stats.rankdata), obtaining ordinary least-squares "
        "(OLS) residuals from regressing each rank vector on Group_Code (with an intercept), and computing the "
        "Pearson correlation between the resulting rank residuals with exact t-statistic t = r * sqrt((N - 3)/(1 - r^2)) "
        "on df = N - 3 = 57 (which matches the closed-form partial Spearman formula to machine precision). As shown "
        "in Table 4, the strong positive associations among Ad Trustworthiness, Purchase Intention, and "
        "Recommendation Intention persist within each group and after controlling for disclosure condition."
    )

    sub_corr_rows = [
        [
            "Ad Trustworthiness vs Purchase Intention",
            "0.7448 (p < 0.0001)",
            "0.7821 (p < 0.0001)",
            "0.7512 (p < 0.0001)",
        ],
        [
            "Ad Trustworthiness vs Recommend Intention",
            "0.5338 (p = 0.0008)",
            "0.8217 (p < 0.0001)",
            "0.6378 (p < 0.0001)",
        ],
        [
            "Purchase Intention vs Recommend Intention",
            "0.7087 (p < 0.0001)",
            "0.8834 (p < 0.0001)",
            "0.7655 (p < 0.0001)",
        ],
    ]
    add_styled_table(
        doc,
        ["Variable Pair", "Control (n=36) rho", "Experimental (n=24) rho", "Partial rho (ctrl Group, df=57)"],
        sub_corr_rows,
        [2.1, 1.4, 1.5, 1.5],
    )
    doc.add_paragraph(
        "Sample-Size Limitation for Subgroup Correlations: Subgroup correlation estimates—particularly within the "
        "Experimental group (n = 24)—have wider confidence intervals and lower statistical power than the pooled "
        "sample, meaning small-to-moderate correlations may be unstable and exact point estimates should be "
        "interpreted with caution."
    )

    # 8. Reliability Analysis
    doc.add_heading("8. Reliability Analysis", level=1)
    doc.add_paragraph(
        "Internal consistency reliability was assessed using Cronbach's alpha (alpha) across grouped multi-item "
        "sets (N = 60). Demographic items, exposure frequency, and the experimental-only impact item were excluded "
        "because they do not measure a single latent construct."
    )

    rel_rows = [
        ["Ad Perception Items (3 items: Attractiveness, Realism, Clarity)", "3", "0.7906", "Acceptable"],
        ["Trust & Behavioral Intentions (3 items: Trust, Purchase, Recommend)", "3", "0.9040", "Excellent"],
        ["Behavioral Intention Subscale (2 items: Purchase, Recommend)", "2", "0.8871", "Good"],
        ["Combined 6-Item Set (all 6 evaluative/outcome items)", "6", "0.8558", "Good"],
    ]
    add_styled_table(
        doc,
        ["Item Grouping", "Items", "Cronbach's alpha", "Internal Consistency"],
        rel_rows,
        [3.3, 0.7, 1.2, 1.3],
    )
    doc.add_paragraph(
        "Important Methodological Caveat: High Cronbach's alpha values (0.79 to 0.90) reflect internal consistency "
        "(inter-item correlation) but do not establish construct validity or unidimensionality. Accordingly, the "
        "combined six-item set is not presented as a validated psychometric instrument. Conceptually, the six items "
        "capture distinct constructs: Ad Attractiveness (aesthetic appeal), Ad Realism (perceived authenticity/lifelikeness), "
        "Product Clarity (post-exposure comprehension of the advertised product), Ad Trustworthiness (credibility of "
        "the advertisement), Purchase Intention (willingness to buy), and Recommendation Intention (word-of-mouth "
        "endorsement). Additional limitations include the small number of items per grouping (2–3 items) and the "
        "modest sample size (N = 60)."
    )

    # 9. Other Relevant Statistical Tests
    doc.add_heading("9. Other Relevant Statistical Tests", level=1)
    doc.add_paragraph(
        "Shapiro–Wilk tests confirmed non-normality for all seven numeric variables in both groups (all p < 0.024), "
        "while Levene's tests confirmed homogeneity of variances (all p > 0.06). Accordingly, two-sided "
        "Mann–Whitney U tests—which evaluate differences in rank distributions between groups rather than "
        "assuming identical distribution shapes or testing medians alone—were used as the primary inferential test, "
        "supplemented by Welch's independent-samples t-tests and Cohen's d effect sizes."
    )
    doc.add_paragraph(
        "Multiple-Comparison Correction Family: Consistent with the research proposal's two primary objectives, "
        "Holm–Bonferroni step-down adjustment (m = 2) was applied to the p-values of the two primary outcomes "
        "(Ad Trustworthiness and Purchase Intention). Recommendation Intention, Ad Attractiveness, Ad Realism, and "
        "post-exposure Product Clarity are treated as secondary/exploratory outcomes, and Social Media Ad Frequency "
        "is a baseline exposure check; these are reported with unadjusted p-values. Holm–Bonferroni correction "
        "applies only to p-values, not to Cohen's d effect sizes."
    )

    test_rows = [
        ["Social Media Ad Freq", "Baseline", "4.03 vs 3.88", "-0.20", "0.4334", "—", "0.5195", "—"],
        ["Ad Attractiveness", "Secondary", "3.44 vs 2.96", "-0.49", "0.0751", "—", "0.0822", "—"],
        ["Ad Realism", "Secondary", "2.94 vs 2.50", "-0.44", "0.1039", "—", "0.0698", "—"],
        ["Product Clarity (post-exp.)", "Secondary", "3.47 vs 3.46", "-0.01", "0.9591", "—", "0.9360", "—"],
        ["Ad Trustworthiness", "Primary (m=2)", "3.44 vs 2.83", "-0.73", "0.0085", "0.0162*", "0.0085", "0.0156*"],
        ["Purchase Intention", "Primary (m=2)", "3.67 vs 3.04", "-0.73", "0.0081", "0.0162*", "0.0078", "0.0156*"],
        ["Recommend Intention", "Secondary", "3.36 vs 2.79", "-0.64", "0.0166", "—", "0.0281*", "—"],
    ]
    add_styled_table(
        doc,
        [
            "Variable (N=60)",
            "Outcome Tier",
            "Ctrl vs Exp M",
            "Cohen's d",
            "Welch raw p-value",
            "Welch Holm-adj. p",
            "MW raw p-value",
            "MW Holm-adj. p",
        ],
        test_rows,
        [1.25, 0.85, 0.85, 0.65, 0.75, 0.75, 0.70, 0.70],
    )
    doc.add_paragraph(
        "Additional Tests & Sensitivity Verification:\n"
        "• Full-Sample Sensitivity Check (N = 66): Re-running all tests with the 6 non-Addis Ababa respondents "
        "included yielded consistent results for the two primary outcomes: Ad Trustworthiness (U = 374.0, raw "
        "p = 0.0295, Holm-adjusted p = 0.0295) and Purchase Intention (U = 321.0, raw p = 0.0038, Holm-adjusted "
        "p = 0.0076), as well as secondary Recommendation Intention (U = 355.5, raw p = 0.0163).\n"
        "• Chi-Square Test on Positive Purchase Intention: The proportion of respondents who agreed or strongly "
        "agreed to consider purchasing was 63.9% (23/36) in Control versus 29.2% (7/24) in Experimental "
        "(Chi-square = 5.625, df = 1, p = 0.0177).\n"
        "• Gender Differences: Mann–Whitney U tests showed no statistically detectable gender differences in Ad "
        "Trustworthiness (p = 0.4546), Purchase Intention (p = 0.2067), or Recommendation Intention (p = 0.2087); "
        "this does not prove equivalence across genders.\n"
        "• Within-Experimental Kruskal–Wallis Test: Across self-reported AI disclosure impact levels (n = 24), "
        "differences in trust (H = 4.49, p = 0.106) and purchase intention (H = 5.06, p = 0.080) were not "
        "statistically significant, likely reflecting low statistical power at n = 24."
    )

    # 10. Interpretation and Discussion of Findings
    doc.add_heading("10. Interpretation and Discussion of Findings", level=1)
    doc.add_paragraph(
        "The empirical results provide clear evidence of notable group differences relevant to Research Question 1 "
        "(Specific Objectives 1 and 2). Respondents in the AI-disclosed group reported significantly lower scores "
        "on both primary outcomes—consumer trust (M = 2.83 vs. 3.44, raw p = 0.0085, Holm-adjusted p = 0.0156, "
        "d = -0.73) and purchase intention (M = 3.04 vs. 3.67, raw p = 0.0078, Holm-adjusted p = 0.0156, d = -0.73)—"
        "as well as the secondary outcome of recommendation intention (M = 2.79 vs. 3.36, raw p = 0.0281, d = -0.64). "
        "On the post-exposure comprehension item, there was no statistically detectable difference in product clarity "
        "between the control and experimental groups (3.47 vs. 3.46, p = 0.9360), though this non-significant "
        "result does not prove equivalence between the conditions."
    )
    doc.add_paragraph(
        "Statistical Significance vs. Practical Importance: While the p-values indicate that the observed differences "
        "in trust and purchase intention are unlikely to be due to chance alone under the null hypothesis, the "
        "practical magnitude is also noteworthy: Cohen's d = -0.73 represents a medium-to-large standardized "
        "difference (roughly 0.61–0.63 points on a 5-point Likert scale), shifting mean ratings from the positive "
        "side of neutral (3.44–3.67) to at or below the neutral midpoint (2.83–3.04), alongside a drop in positive "
        "purchase agreement from 63.9% to 29.2%. However, given the modest sample size (N = 60), confidence "
        "intervals around these point estimates remain relatively wide, and self-reported intentions may not "
        "translate one-for-one into real-world purchasing behavior."
    )
    doc.add_paragraph(
        "Because random assignment between the two separate Google Forms was not documented, these findings "
        "should be interpreted as observed group differences and associations rather than proven causal effects. "
        "Nevertheless, the pattern aligns with Grigsby et al. (2025) and Kučinskas & Survilaite (2025), who "
        "reported that AI disclosure is associated with reduced perceived authenticity and trust. Furthermore, "
        "the strong positive Spearman correlations between Ad Trustworthiness and Purchase Intention—observed "
        "overall (rho = 0.7809), within Control (rho = 0.7448), within Experimental (rho = 0.7821), and after "
        "controlling for experimental condition (partial rho = 0.7512, p < 0.0001)—indicate that lower ad trust "
        "is closely associated with lower willingness to buy and recommend advertised products, without implying "
        "causal direction."
    )

    # 11. Summary of Major Findings
    doc.add_heading("11. Summary of Major Findings", level=1)
    doc.add_paragraph(
        "1. Lower Ad Trustworthiness in the AI-Disclosed Group (Primary Outcome): Experimental respondents "
        "reported significantly lower trust (M = 2.83 vs. 3.44; MW raw p = 0.0085, Holm-adjusted p = 0.0156, "
        "Cohen's d = -0.73).\n"
        "2. Lower Purchase Intention in the AI-Disclosed Group (Primary Outcome): Experimental respondents reported "
        "significantly lower purchase intention (M = 3.04 vs. 3.67; MW raw p = 0.0078, Holm-adjusted p = 0.0156, "
        "Cohen's d = -0.73), with positive purchase agreement at 29.2% versus 63.9% in Control.\n"
        "3. Lower Recommendation Intention in the AI-Disclosed Group (Secondary Outcome): Experimental respondents "
        "reported lower recommendation intention (M = 2.79 vs. 3.36; MW raw p = 0.0281, Cohen's d = -0.64).\n"
        "4. Strong Trust–Intention Association: Ad Trustworthiness was strongly associated with Purchase Intention "
        "both overall (rho = 0.7809) and after controlling for group condition (partial rho = 0.7512, p < 0.0001).\n"
        "5. Internal Consistency (With Validity Caveat): Multi-item groupings showed Cronbach's alpha from 0.7906 "
        "to 0.9040, though internal consistency alone does not establish construct validity.\n"
        "6. Unanswered Product-Type Question: Product-type differences (RQ2 / Specific Objective 3) could not be "
        "tested due to aggregate questionnaire measurement across the three advertised products."
    )

    # 12. Limitations of the Analysis
    doc.add_heading("12. Limitations of the Analysis", level=1)
    doc.add_paragraph(
        "1. Undocumented Random Assignment: Although random assignment was planned in the proposal, data were "
        "collected via two separate Google Forms without a documented randomization mechanism, preventing "
        "definitive causal claims.\n"
        "2. Inability to Test Product-Type Moderation (RQ2): Although three products (snack, sunscreen, ear-buds) "
        "were shown, responses were collected as single aggregate ratings rather than per-product ratings.\n"
        "3. Age Concentration: 95.0% of Addis Ababa respondents (57/60) were aged 18–24 years, limiting "
        "generalizability to older consumer segments.\n"
        "4. Sample Size & Subgroup Power: The primary sample (N = 60; 36 Control vs. 24 Experimental) has unequal "
        "group sizes and limited statistical power for subgroup analyses (e.g., subgroup correlations at n = 24).\n"
        "5. Self-Reported Intentions & Geographic Scope: The study measures self-reported trust and purchase "
        "intentions rather than actual purchasing behavior, and is specific to Addis Ababa, Ethiopia."
    )

    # References
    doc.add_heading("References", level=1)
    doc.add_paragraph(
        "Grigsby, J. L., Michelsen, M., & Zamudio, C. (2025). Service ads in the era of generative AI: "
        "Disclosures, trust, and intangibility. Journal of Retailing and Consumer Services, 84, Article 104231. "
        "https://doi.org/10.1016/j.jretconser.2025.104231"
    )
    doc.add_paragraph(
        "Kučinskas, G., & Survilaite, E. (2025). Revealing AI involvement in ad creation: Effects on "
        "authenticity, brand perceptions and consumer intentions. Journal of Information Systems Engineering and "
        "Management, 10(16s). https://doi.org/10.52783/jisem.v10i16s.2659"
    )

    try:
        doc.save(OUT_DOCX)
        print(f"Successfully generated {OUT_DOCX}")
    except PermissionError:
        fallback = os.path.join(ANALYSIS_DIR, "Data_Analysis_Report_Updated.docx")
        doc.save(fallback)
        print(f"Target locked by Word; saved updated report to {fallback}")


if __name__ == "__main__":
    main()
