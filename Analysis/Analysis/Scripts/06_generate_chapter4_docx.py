"""
06_generate_chapter4_docx.py
Generates Analysis/Chapter_4_Findings_and_Discussion.docx from the verified
Chapter 4 structure, tables, and existing charts.
"""

import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ANALYSIS_DIR = os.path.join(BASE_DIR, "Analysis")
CHART_DIR = os.path.join(ANALYSIS_DIR, "Charts and Graphs")
OUT_DOCX = os.path.join(ANALYSIS_DIR, "Chapter_4_Findings_and_Discussion.docx")


def set_cell_shading(cell, fill_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def add_styled_table(doc, caption, headers, rows, col_widths=None):
    cap_p = doc.add_paragraph()
    cap_p.paragraph_format.space_before = Pt(6)
    cap_p.paragraph_format.space_after = Pt(3)
    cr = cap_p.add_run(caption)
    cr.bold = True
    cr.font.size = Pt(10)
    cr.font.color.rgb = RGBColor(31, 78, 121)

    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    hdr_cells = table.rows[0].cells
    for j, h in enumerate(headers):
        hdr_cells[j].text = str(h)
        set_cell_shading(hdr_cells[j], "1F4E79")
        p = hdr_cells[j].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.runs[0]
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
        run.font.size = Pt(9)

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
            run.font.size = Pt(8.8)
            if is_total:
                run.bold = True

    if col_widths:
        for row in table.rows:
            for j, w in enumerate(col_widths):
                row.cells[j].width = Inches(w)
    doc.add_paragraph()
    return table


def add_figure(doc, img_name, caption, width_in=6.1):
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

    for section in doc.sections:
        section.top_margin = Inches(0.9)
        section.bottom_margin = Inches(0.9)
        section.left_margin = Inches(0.95)
        section.right_margin = Inches(0.95)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(11.5)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.3

    # Header Block
    tp = doc.add_paragraph()
    tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = tp.add_run(
        "CHAPTER 4\n"
        "RESEARCH FINDINGS, ANALYSIS, AND DISCUSSION"
    )
    r.bold = True
    r.font.size = Pt(15)
    r.font.color.rgb = RGBColor(31, 78, 121)

    sp = doc.add_paragraph()
    sp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sr = sp.add_run(
        "The Effect of AI-Generated Advertising Disclosure on Consumer Trust and Purchase Intention: "
        "An Experimental Study in Addis Ababa, Ethiopia\n"
        "Addis Ababa University | College of Natural and Computational Sciences | Department of Information Systems"
    )
    sr.font.size = Pt(10)
    sr.font.color.rgb = RGBColor(80, 80, 80)

    # 4.1 Introduction
    doc.add_heading("4.1 Introduction", level=1)
    doc.add_paragraph(
        "This chapter presents the empirical findings, statistical analyses, and academic interpretation of the study "
        "titled \"The Effect of AI-Generated Advertising Disclosure on Consumer Trust and Purchase Intention: An "
        "Experimental Study in Addis Ababa, Ethiopia.\" The primary objective of the study is to examine whether "
        "disclosing that social media advertisements were created with the assistance of artificial intelligence (AI) "
        "is associated with differences in consumer trust and purchase intention among residents of Addis Ababa."
    )
    doc.add_paragraph(
        "The analysis is structured around the research questions and specific objectives defined in the research proposal:\n"
        "• Research Question 1 (RQ1): Does AI-generated advertising disclosure significantly affect consumer trust and "
        "purchase intention among consumers in Addis Ababa? (Addressing Specific Objectives 1 and 2.)\n"
        "• Research Question 2 (RQ2): Does the effect of AI-generated advertising disclosure on consumer trust and "
        "purchase intention differ across product types? (Addressing Specific Objective 3.)"
    )
    doc.add_paragraph(
        "Consistent with the proposal, Ad Trustworthiness and Purchase Intention are treated as the two primary "
        "outcomes of the study, while Recommendation Intention and post-exposure advertisement evaluation items "
        "(Ad Attractiveness, Ad Realism, and Product Clarity) are analyzed as secondary or exploratory outcomes. "
        "As documented in Section 4.10, RQ2 could not be tested statistically because the administered questionnaires "
        "recorded single aggregate ratings across the three advertised products rather than separate per-product ratings. "
        "Furthermore, because random assignment between the two Google Forms was not documented, the study is framed "
        "as a quasi-experimental two-group comparison, and observed group differences are interpreted as associations "
        "rather than definitive proof of causation."
    )

    # 4.2 Respondent Demographic Profile
    doc.add_heading("4.2 Respondent Demographic Profile", level=1)
    doc.add_paragraph(
        "A total of 66 raw responses were collected electronically between December 8 and December 9, 2026 across the "
        "Control (Non-Disclosed, n = 38) and Experimental (AI-Disclosed, n = 28) forms. All 66 respondents (100.0%) "
        "provided informed consent, and zero missing values were recorded. Because the study's target population is "
        "residents of Addis Ababa, Ethiopia, six respondents who reported not currently living in Addis Ababa (2 in "
        "Control, 4 in Experimental) were excluded from the primary analytical sample, yielding N = 60 Addis Ababa "
        "residents (n = 36 Control; n = 24 Experimental). All 66 responses were retained in a separate sensitivity "
        "dataset to verify robustness."
    )
    add_styled_table(
        doc,
        "Table 4.1: Demographic Profile and Baseline Social Media Ad Exposure (N = 60 Addis Ababa Residents)",
        ["Characteristic", "Category", "Control (n=36)", "Experimental (n=24)", "Total (N=60)"],
        [
            ["Gender", "Female", "21 (58.3%)", "12 (50.0%)", "33 (55.0%)"],
            ["", "Male", "15 (41.7%)", "12 (50.0%)", "27 (45.0%)"],
            ["Age Group", "18–24 years old", "33 (91.7%)", "24 (100.0%)", "57 (95.0%)"],
            ["", "24–30 years old", "3 (8.3%)", "0 (0.0%)", "3 (5.0%)"],
            ["Social Media Ad Exposure", "Never", "0 (0.0%)", "0 (0.0%)", "0 (0.0%)"],
            ["", "Rarely", "0 (0.0%)", "1 (4.2%)", "1 (1.7%)"],
            ["", "Sometimes", "11 (30.6%)", "4 (16.7%)", "15 (25.0%)"],
            ["", "Frequently", "13 (36.1%)", "16 (66.7%)", "29 (48.3%)"],
            ["", "Very frequently", "12 (33.3%)", "3 (12.5%)", "15 (25.0%)"],
            ["Total", "", "36 (100.0%)", "24 (100.0%)", "60 (100.0%)"],
        ],
        [1.5, 1.3, 1.2, 1.3, 1.2],
    )
    doc.add_paragraph(
        "As shown in Table 4.1, the primary sample was relatively balanced by gender (55.0% female, 45.0% male), and a "
        "Pearson Chi-square test indicated no statistically detectable difference in gender composition between the "
        "Control (58.3% female) and Experimental (50.0% female) groups (Chi-square = 0.1375, df = 1, p = 0.7108). "
        "Respondents were heavily concentrated in the 18–24 years bracket (95.0% overall: 91.7% in Control and 100.0% "
        "in Experimental), with only 3 respondents (5.0%) aged 24–30 years. Baseline exposure to social media "
        "advertisements was high across both groups (73.3% encountering ads \"Frequently\" or \"Very frequently\")."
    )
    add_figure(
        doc,
        "01_sample_composition_and_demographics.png",
        "Figure 4.1: Sample residency screening (N = 66), gender distribution by condition (N = 60), and age-group distribution (N = 60).",
    )

    # 4.3 Descriptive Analysis
    doc.add_heading("4.3 Descriptive Analysis", level=1)
    doc.add_paragraph(
        "Table 4.2 summarizes the descriptive statistics—mean, standard deviation (SD), median, and interquartile range "
        "(IQR)—for all numeric 5-point Likert items across the overall Addis Ababa sample (N = 60) and by condition."
    )
    add_styled_table(
        doc,
        "Table 4.2: Descriptive Statistics for Study Variables (N = 60 Addis Ababa Residents)",
        ["Variable (1–5 Scale)", "Overall M (SD)", "Control M (SD)", "Control Med (IQR)", "Exp. M (SD)", "Exp. Med (IQR)"],
        [
            ["Social Media Ad Freq (Baseline)", "3.97 (0.76)", "4.03 (0.81)", "4.00 (2.00)", "3.88 (0.68)", "4.00 (0.00)"],
            ["Ad Attractiveness", "3.25 (1.02)", "3.44 (0.97)", "3.00 (1.00)", "2.96 (1.04)", "3.00 (2.00)"],
            ["Ad Realism", "2.77 (1.03)", "2.94 (1.01)", "3.00 (2.00)", "2.50 (1.02)", "2.50 (1.00)"],
            ["Product Clarity (Post-Exposure)", "3.47 (1.02)", "3.47 (1.03)", "4.00 (1.00)", "3.46 (1.02)", "4.00 (1.25)"],
            ["Ad Trustworthiness (Primary)", "3.20 (0.88)", "3.44 (0.81)", "3.50 (1.00)", "2.83 (0.87)", "3.00 (2.00)"],
            ["Purchase Intention (Primary)", "3.42 (0.91)", "3.67 (0.86)", "4.00 (1.00)", "3.04 (0.86)", "3.00 (2.00)"],
            ["Recommend Intention (Secondary)", "3.13 (0.93)", "3.36 (0.93)", "3.00 (1.00)", "2.79 (0.83)", "3.00 (1.00)"],
        ],
        [1.7, 0.95, 0.95, 0.95, 0.95, 0.95],
    )
    doc.add_paragraph(
        "On Ad Trustworthiness, Control respondents leaned positive (M = 3.44; 50.0% agreeing/strongly agreeing), "
        "whereas Experimental respondents leaned negative (M = 2.83; 45.8% disagreeing, 25.0% neutral, 29.2% agreeing). "
        "On Purchase Intention, 63.9% of Control respondents agreed or strongly agreed to consider purchasing (M = 3.67), "
        "compared with 29.2% in the Experimental group (M = 3.04). Within the Experimental group (n = 24), when asked "
        "whether knowing AI was used affected product trust, 37.5% (n = 9) answered \"Yes it affected it\", 25.0% "
        "(n = 6) answered \"Moderately affected\", and 37.5% (n = 9) answered \"No it is not affected\"."
    )
    add_figure(
        doc,
        "05_likert_distribution_outcomes.png",
        "Figure 4.2: Stacked percentage distributions of 5-point Likert responses for Ad Trustworthiness, Purchase Intention, and Recommendation Intention (N = 60).",
    )

    # 4.4 Analysis of Primary Research Outcomes
    doc.add_heading("4.4 Analysis of Primary Research Outcomes", level=1)
    doc.add_paragraph(
        "Shapiro–Wilk tests indicated non-normality across all numeric Likert variables in both groups (all p < 0.024), "
        "while Levene's tests showed no statistically detectable violation of variance homogeneity (all p > 0.06). "
        "Two-sided Mann–Whitney U tests—which evaluate differences in rank distributions between groups rather than "
        "assuming identical shapes or testing medians alone—were used as the primary inferential test, supplemented by "
        "Welch's independent-samples t-tests and Cohen's d effect sizes. Holm–Bonferroni step-down adjustment (m = 2) "
        "was applied to the p-values of the two primary outcomes (Ad Trustworthiness and Purchase Intention); Holm "
        "adjustment applies to p-values only, not to Cohen's d."
    )
    add_styled_table(
        doc,
        "Table 4.3: Primary Outcome Hypothesis Tests Comparing Control (n = 36) and Experimental (n = 24) Groups (N = 60)",
        ["Primary Outcome", "Ctrl M (SD)", "Exp M (SD)", "Cohen's d", "Welch t (raw p)", "Welch Holm p", "MW U (raw p)", "MW Holm p"],
        [
            ["Ad Trustworthiness", "3.44 (0.81)", "2.83 (0.87)", "-0.73", "-2.745 (0.0085)", "0.0162*", "267.0 (0.0085)", "0.0156*"],
            ["Purchase Intention", "3.67 (0.86)", "3.04 (0.86)", "-0.73", "-2.758 (0.0081)", "0.0162*", "264.5 (0.0078)", "0.0156*"],
        ],
        [1.25, 0.75, 0.75, 0.65, 0.95, 0.70, 0.90, 0.70],
    )
    doc.add_paragraph(
        "Ad Trustworthiness (Specific Objective 1 / RQ1): The Mann–Whitney U test showed a statistically significant "
        "difference in rank distributions (U = 267.0, raw p = 0.0085, Holm-adjusted p = 0.0156, rank-biserial r = -0.382), "
        "corroborated by Welch's t-test (t = -2.745, raw p = 0.0085, Holm-adjusted p = 0.0162, Cohen's d = -0.73).\n"
        "Purchase Intention (Specific Objective 2 / RQ1): The Mann–Whitney U test likewise showed a statistically "
        "significant difference in rank distributions (U = 264.5, raw p = 0.0078, Holm-adjusted p = 0.0156, rank-biserial "
        "r = -0.388), corroborated by Welch's t-test (t = -2.758, raw p = 0.0081, Holm-adjusted p = 0.0162, Cohen's d = -0.73). "
        "A supplementary Chi-square test confirmed lower positive purchase agreement in Experimental (29.2%, 7/24) than "
        "Control (63.9%, 23/36; Chi-square = 5.625, df = 1, p = 0.0177).\n"
        "Sensitivity Verification (N = 66): Re-running the primary tests on all 66 responses yielded consistent results: "
        "Ad Trustworthiness (U = 374.0, raw p = 0.0295, Holm p = 0.0295, d = -0.58) and Purchase Intention (U = 321.0, "
        "raw p = 0.0038, Holm p = 0.0076, d = -0.74) remained significantly lower in the AI-disclosed group."
    )
    add_figure(
        doc,
        "04_trust_and_intentions_comparison.png",
        "Figure 4.3: Group means and 95% confidence intervals for Ad Trustworthiness (primary), Purchase Intention (primary), and Recommendation Intention (secondary) across conditions (N = 60).",
    )

    # 4.5 Analysis of Secondary Outcomes
    doc.add_heading("4.5 Analysis of Secondary Outcomes", level=1)
    doc.add_paragraph(
        "Exploratory comparisons were conducted on Recommendation Intention, Ad Attractiveness, Ad Realism, and "
        "post-exposure Product Clarity, alongside baseline Social Media Ad Frequency (unadjusted p-values)."
    )
    add_styled_table(
        doc,
        "Table 4.4: Secondary and Exploratory Group Comparisons (N = 60 Addis Ababa Residents)",
        ["Variable", "Role", "Control M (SD)", "Experimental M (SD)", "Cohen's d", "Welch t (raw p)", "MW U (raw p)"],
        [
            ["Social Media Ad Freq", "Baseline Check", "4.03 (0.81)", "3.88 (0.68)", "-0.20", "-0.789 (0.4334)", "392.0 (0.5195)"],
            ["Ad Attractiveness", "Secondary", "3.44 (0.97)", "2.96 (1.04)", "-0.49", "-1.820 (0.0751)", "321.0 (0.0822)"],
            ["Ad Realism", "Secondary", "2.94 (1.01)", "2.50 (1.02)", "-0.44", "-1.657 (0.1039)", "316.0 (0.0698)"],
            ["Product Clarity", "Secondary (Post-Exp.)", "3.47 (1.03)", "3.46 (1.02)", "-0.01", "-0.051 (0.9591)", "426.5 (0.9360)"],
            ["Recommend Intention", "Secondary", "3.36 (0.93)", "2.79 (0.83)", "-0.64", "-2.474 (0.0166*)", "293.0 (0.0281*)"],
        ],
        [1.2, 1.05, 0.9, 0.95, 0.65, 0.95, 0.9],
    )
    doc.add_paragraph(
        "Recommendation Intention was significantly lower in the Experimental group (M = 2.79 vs. 3.36, U = 293.0, "
        "unadjusted p = 0.0281, d = -0.64). Ad Attractiveness (p = 0.0822) and Ad Realism (p = 0.0698) were directionally "
        "lower but did not reach statistical significance at alpha = 0.05. On post-exposure Product Clarity, there was no "
        "statistically detectable difference between the control and experimental groups (M = 3.47 vs. 3.46, U = 426.5, "
        "p = 0.9360); however, this result should not be interpreted as proof that the two conditions are equivalent. "
        "Similarly, Mann–Whitney U tests across gender (p > 0.20) and Kruskal–Wallis tests across disclosure-impact "
        "categories within the Experimental group (n = 24; p = 0.106 for Trust, p = 0.080 for Purchase Intention) were "
        "not statistically significant and do not prove equivalence."
    )

    # 4.6 Correlation Analysis
    doc.add_heading("4.6 Correlation Analysis", level=1)
    doc.add_paragraph(
        "Spearman's rank-order correlation (rho) was used to assess monotonic associations among ordinal variables. "
        "Correlations indicate association and do not establish causation. Table 4.5 reports overall (N = 60), "
        "subgroup (Control n = 36; Experimental n = 24), and partial Spearman correlations controlling for experimental "
        "condition (Group_Code, df = 57), computed via OLS residualization of rank-transformed variables."
    )
    add_styled_table(
        doc,
        "Table 4.5: Spearman Rank-Order Correlations (Overall, Subgroups, and Partial Controlling for Group)",
        ["Variable Pair", "Overall (N=60) rho (p)", "Control (n=36) rho (p)", "Exp. (n=24) rho (p)", "Partial rho (df=57)"],
        [
            ["Ad Trustworthiness – Purchase Intention", "0.7809 (< 0.0001)", "0.7448 (< 0.0001)", "0.7821 (< 0.0001)", "0.7512 (< 0.0001)"],
            ["Ad Trustworthiness – Recommend Intention", "0.6724 (< 0.0001)", "0.5338 (0.0008)", "0.8217 (< 0.0001)", "0.6378 (< 0.0001)"],
            ["Purchase Intention – Recommend Intention", "0.7873 (< 0.0001)", "0.7087 (< 0.0001)", "0.8834 (< 0.0001)", "0.7655 (< 0.0001)"],
        ],
        [1.8, 1.2, 1.2, 1.2, 1.2],
    )
    doc.add_paragraph(
        "Ad Trustworthiness correlated strongly with Purchase Intention overall (rho = 0.7809), within both subgroups, "
        "and after controlling for experimental condition (partial rho = 0.7512, p < 0.0001). Moderate positive overall "
        "correlations were also observed between Ad Attractiveness and Purchase Intention (rho = 0.4859, p = 0.0001), "
        "Ad Realism and Trustworthiness (rho = 0.4526, p = 0.0003), and Product Clarity and Purchase Intention "
        "(rho = 0.4095, p = 0.0012). Subgroup estimates (especially n = 24) have wider confidence intervals and lower "
        "power, so exact subgroup differences should be interpreted cautiously."
    )
    add_figure(
        doc,
        "07_correlation_heatmap.png",
        "Figure 4.4: Spearman rank-order correlation matrix across study variables (N = 60 Addis Ababa residents).",
        width_in=5.4,
    )

    # 4.7 Reliability Analysis
    doc.add_heading("4.7 Reliability Analysis", level=1)
    doc.add_paragraph(
        "Cronbach's alpha (alpha) was computed across four multi-item groupings (N = 60). Demographic, frequency, and "
        "group-specific items were excluded."
    )
    add_styled_table(
        doc,
        "Table 4.6: Internal Consistency Reliability (Cronbach's Alpha, N = 60)",
        ["Item Grouping", "Items", "Cronbach's alpha", "Internal Consistency"],
        [
            ["Ad Perception Items (Attractiveness, Realism, Clarity)", "3", "0.7906", "Acceptable"],
            ["Trust & Behavioral Intentions (Trust, Purchase, Recommend)", "3", "0.9040", "Excellent"],
            ["Behavioral Intention Subscale (Purchase, Recommend)", "2", "0.8871", "Good"],
            ["Combined 6-Item Set (All Evaluative & Outcome Items)", "6", "0.8558", "Good"],
        ],
        [3.3, 0.7, 1.2, 1.3],
    )
    doc.add_paragraph(
        "While Cronbach's alpha values (0.7906 to 0.9040) indicate acceptable-to-excellent internal consistency, "
        "internal consistency does not establish construct validity or unidimensionality. The combined 6-item set is "
        "not presented as a validated psychometric instrument; conceptually, the items measure distinct constructs "
        "(visual attractiveness, perceived realism, post-exposure product clarity, advertisement trustworthiness, "
        "purchase intention, and word-of-mouth recommendation intention)."
    )

    # 4.8 Discussion of Findings
    doc.add_heading("4.8 Discussion of Findings", level=1)
    doc.add_paragraph(
        "The empirical results demonstrate that respondents exposed to AI-disclosed advertisements reported significantly "
        "lower Ad Trustworthiness (M = 2.83 vs. 3.44, Holm p = 0.0156, d = -0.73) and Purchase Intention (M = 3.04 vs. "
        "3.67, Holm p = 0.0156, d = -0.73) than respondents viewing identical non-disclosed advertisements, alongside lower "
        "Recommendation Intention (M = 2.79 vs. 3.36, p = 0.0281, d = -0.64). A plausible explanation is that explicit "
        "AI disclosure heightens consumer skepticism regarding product authenticity and claim reliability, which aligns "
        "with the strong partial correlation between Ad Trustworthiness and Purchase Intention (partial rho = 0.7512)."
    )
    doc.add_paragraph(
        "These findings are consistent with Grigsby et al. (2025), who reported that AI disclosure can reduce consumer "
        "trust and positive attitudes toward advertisements, and Kučinskas and Survilaite (2025), who found that revealing "
        "AI involvement can negatively affect perceived authenticity, brand trust, and behavioral intentions. They also "
        "echo Wang et al. (2025) regarding the close interplay between AI transparency, consumer trust, and behavioral "
        "intentions. Compared with the US survey by Williamson et al. (2026)—where 73% reported that knowing an ad used "
        "AI would increase or make no difference to purchase likelihood—our Addis Ababa sample showed a pronounced "
        "downward shift in positive purchase agreement (63.9% to 29.2%), underscoring that consumer reactions to AI "
        "disclosure are context-dependent. In terms of practical importance, d = -0.73 represents a medium-to-large shift "
        "across the neutral midpoint, though the modest sample size (N = 60) leaves uncertainty around the exact population magnitude."
    )

    # 4.9 Practical Implications
    doc.add_heading("4.9 Practical Implications", level=1)
    doc.add_paragraph(
        "1. Businesses and Advertisers: Bare AI-disclosure labels may be associated with lower consumer trust and purchase "
        "willingness; pairing disclosure with verifiable product evidence (real photos, clear specifications, customer "
        "reviews) may help mitigate skepticism.\n"
        "2. Digital Marketing Practitioners: Because Ad Realism and Ad Attractiveness correlate positively with Ad "
        "Trustworthiness, practitioners should prioritize realistic, culturally resonant visuals.\n"
        "3. Consumers: Standardized disclosures paired with accurate product information support informed decision-making.\n"
        "4. Organizations Using AI-Generated Advertising: Organizations should pilot-test AI-disclosed campaigns on "
        "local Addis Ababa target audiences before full deployment."
    )

    # 4.10 Research Limitations
    doc.add_heading("4.10 Research Limitations", level=1)
    doc.add_paragraph(
        "1. Undocumented Random Assignment: Two separate Google Forms were used without a documented randomization "
        "protocol, preventing definitive causal claims.\n"
        "2. Modest and Unequal Sample Sizes: N = 60 (36 Control vs. 24 Experimental) limits power for secondary and "
        "subgroup analyses.\n"
        "3. Age Concentration: 95.0% (57/60) were aged 18–24 years, limiting generalizability to older consumers.\n"
        "4. Self-Reported Intentions: The study measured self-reported intentions rather than actual purchasing behavior.\n"
        "5. Inability to Test Product-Type Differences (RQ2): Per-product ratings were not collected for the three "
        "advertised products (snack, sunscreen, ear-buds), preventing statistical testing of RQ2."
    )

    # 4.11 Chapter Summary
    doc.add_heading("4.11 Chapter Summary", level=1)
    doc.add_paragraph(
        "This chapter presented the empirical findings for N = 60 Addis Ababa residents (with N = 66 sensitivity "
        "verification). On both primary outcomes, the AI-disclosed group reported significantly lower Ad Trustworthiness "
        "(Holm p = 0.0156, d = -0.73) and Purchase Intention (Holm p = 0.0156, d = -0.73) than the non-disclosed group, "
        "and Ad Trustworthiness correlated strongly with Purchase Intention (partial rho = 0.7512, p < 0.0001). These "
        "quasi-experimental findings address RQ1, while RQ2 remains unanswered due to aggregate product measurement. "
        "The next chapter presents the study's conclusions and recommendations."
    )

    # References
    doc.add_heading("References", level=1)
    refs = [
        "Grigsby, J. L., Michelsen, M., & Zamudio, C. (2025). Service ads in the era of generative AI: Disclosures, trust, and intangibility. Journal of Retailing and Consumer Services, 84, Article 104231. https://doi.org/10.1016/j.jretconser.2025.104231",
        "Kučinskas, G., & Survilaite, E. (2025). Revealing AI involvement in ad creation: Effects on authenticity, brand perceptions and consumer intentions. Journal of Information Systems Engineering and Management, 10(16s). https://doi.org/10.52783/jisem.v10i16s.2659",
        "Wang, Y., Sauka, K., & Situmeang, F. B. I. (2025). Anthropomorphism and transparency interplay on consumer behaviour in generative AI-driven marketing communication. Journal of Consumer Marketing, 42(4), 512–536. https://doi.org/10.1108/JCM-04-2024-6806",
        "Williamson, D. A., Koch, J., & Giegerich, C. (2026, January 15). The AI ad gap widens. Interactive Advertising Bureau. https://www.iab.com/insights/the-ai-gap-widens/",
    ]
    for ref in refs:
        doc.add_paragraph(ref)

    doc.save(OUT_DOCX)
    print(f"Successfully generated {OUT_DOCX}")


if __name__ == "__main__":
    main()
