#!/usr/bin/env python3
"""Build Municipal_Witness_Test_Package.docx for the DER Program Office."""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1F, 0x38, 0x64)
GREY = RGBColor(0x44, 0x44, 0x44)
HDR_FILL = "1F3864"
ALT_FILL = "EDF1F8"
NOTE_FILL = "F2F2F2"

doc = Document()

# ---------------------------------------------------------------- base styles
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(10)
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.space_before = Pt(0)

for name, size, color, before, after in [
    ("Heading 1", 13, NAVY, 16, 6),
    ("Heading 2", 11, NAVY, 12, 4),
    ("Heading 3", 10, NAVY, 10, 3),
]:
    s = doc.styles[name]
    s.font.name = "Calibri"
    s.font.size = Pt(size)
    s.font.bold = True
    s.font.color.rgb = color
    s.paragraph_format.space_before = Pt(before)
    s.paragraph_format.space_after = Pt(after)
    s.paragraph_format.keep_with_next = True

sec = doc.sections[0]
sec.top_margin = Inches(0.75)
sec.bottom_margin = Inches(0.7)
sec.left_margin = Inches(0.8)
sec.right_margin = Inches(0.8)


def shade(cell, hexfill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexfill)
    tcPr.append(shd)


def cell_text(cell, text, bold=False, size=8.5, italic=False, color=None,
              align=None):
    """Write text into a cell, honouring inline **bold** segments and \n breaks."""
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.space_before = Pt(1)
    if align is not None:
        p.alignment = align
    for i, part in enumerate(str(text).split("\n")):
        if i:
            p = cell.add_paragraph()
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.space_before = Pt(0)
        for j, chunk in enumerate(part.split("**")):
            if not chunk:
                continue
            r = p.add_run(chunk)
            r.font.size = Pt(size)
            r.bold = bold or (j % 2 == 1)
            r.italic = italic
            if color is not None:
                r.font.color.rgb = color
    return cell


def add_table(headers, rows, widths, size=8.5, header_size=8.5, align_center=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0]
    for i, h in enumerate(headers):
        c = hdr.cells[i]
        cell_text(c, h, bold=True, size=header_size,
                  color=RGBColor(0xFF, 0xFF, 0xFF))
        shade(c, HDR_FILL)
    # repeat header row
    trPr = hdr._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for ci, val in enumerate(row):
            cell_text(cells[ci], val, size=size)
            if ri % 2 == 1:
                shade(cells[ci], ALT_FILL)
    for row in t.rows:
        trPr2 = row._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit")
        cs.set(qn("w:val"), "true")
        trPr2.append(cs)
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def para(text, bold=False, italic=False, size=10, space_after=6, align=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    if align is not None:
        p.alignment = align
    # support **bold** inline segments
    chunks = text.split("**")
    for i, ch in enumerate(chunks):
        if not ch:
            continue
        r = p.add_run(ch)
        r.font.size = Pt(size)
        r.italic = italic
        r.bold = bold or (i % 2 == 1)
    return p


def bullet(text, size=10, style="List Bullet"):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Inches(0.28)
    chunks = text.split("**")
    for i, ch in enumerate(chunks):
        if not ch:
            continue
        r = p.add_run(ch)
        r.font.size = Pt(size)
        r.bold = (i % 2 == 1)
    return p


def numbered(text, size=10):
    return bullet(text, size=size, style="List Number")


def hrule():
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "1F3864")
    pbdr.append(bottom)
    pPr.append(pbdr)


def field(paragraph, instr):
    r = paragraph.add_run()
    f1 = OxmlElement("w:fldChar")
    f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = instr
    f2 = OxmlElement("w:fldChar")
    f2.set(qn("w:fldCharType"), "end")
    r._r.append(f1)
    r._r.append(it)
    r._r.append(f2)
    return r


# ---------------------------------------------------------------- header / footer
hp = sec.header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
hr = hp.add_run("Alleniom Utilities · DER Program Office  |  Municipal Witness-Test Scope & Scheduling Package  |  Record date 07/14/2025")
hr.font.size = Pt(7.5)
hr.font.color.rgb = GREY

fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run("Doc no. COMM-PKG-MUNI-2025-07 · Rev 0 · 07/14/2025 · Owner: DER Program Office · Filed /DER_Program/Commissioning/Municipal     Page ")
r.font.size = Pt(7.5)
r.font.color.rgb = GREY
fr = field(fp, "PAGE")
fr.font.size = Pt(7.5)
fr.font.color.rgb = GREY
r2 = fp.add_run(" of ")
r2.font.size = Pt(7.5)
r2.font.color.rgb = GREY
fr2 = field(fp, "NUMPAGES")
fr2.font.size = Pt(7.5)
fr2.font.color.rgb = GREY

# ---------------------------------------------------------------- title block
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(0)
r = p.add_run("ALLENIOM UTILITIES — DER PROGRAM OFFICE")
r.font.size = Pt(9)
r.bold = True
r.font.color.rgb = GREY

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(0)
r = p.add_run("MUNICIPAL WITNESS-TEST SCOPE AND SCHEDULING PACKAGE")
r.font.size = Pt(20)
r.bold = True
r.font.color.rgb = NAVY

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
r = p.add_run("Municipal commissioning batch — Checklist_Cravenwood_High.pdf through Checklist_Tresbay_Community_Center.pdf")
r.font.size = Pt(10.5)
r.italic = True
r.font.color.rgb = GREY

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
r = p.add_run("4200 Veldmere Boulevard, Halston, Alleron 01HA · (612) 555-0100 · alleniom.com")
r.font.size = Pt(8)
r.font.color.rgb = GREY

add_table(
    ["Document control", "Entry"],
    [
        ["Document", "Municipal Witness-Test Scope and Scheduling Package (this file: Municipal_Witness_Test_Package.docx)"],
        ["Doc no. / rev / date", "COMM-PKG-MUNI-2025-07 · Rev 0 · record date 07/14/2025"],
        ["Prepared by", "DER Program Office — commissioning coordination, for Standards Engineering"],
        ["Case", "DER Program Backlog Review — case #45 “Process the municipal witness-test waiver batch” (assignee Evan Solberg, Standards Engineering)"],
        ["Governing procedure", "ENG-PRC-014 Rev 3 — DER Witness Test & Waiver Procedure (effective 04/30/2025)"],
        ["Reference edition", "CEL-2025-Q2 Certified Equipment List — published 04/30/2025, supersedes CEL-2024-Q4 (published 10/31/2024)"],
        ["Filed at", "/DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx (DER Program Office document store)"],
        ["Status", "Determinations issued. Standards Engineering waiver disposition on the waiver-eligible arrays is **not** made here and remains with Standards Engineering."],
    ],
    widths=[1.55, 5.35], size=8.5,
)

# ---------------------------------------------------------------- 1
doc.add_heading("1. Purpose, and what this package does and does not decide", level=1)
para("Standards Engineering has asked for (a) the witness-test scope and scheduling package for the municipal arrays in this batch that need an on-site witness test, and (b) the list of arrays the System Operations Center (SOC) can be asked to release as the record stands at 07/14/2025, ahead of the 08/15/2025 response to the Alleron Municipal League. This package issues both.")
para("It states, for every array in the batch: whether the array is still in scope at the record date; whether the inverter (power conversion equipment) actually installed at the site is carried on the current Certified Equipment List; the determination that follows with the basis relied on; and, where the equipment is not carried, the tests to be performed, their basis, who performs and who witnesses them, and what has to be on file first.")
para("**Two limits on this package.** First, the waiver disposition is Standards Engineering’s and is not made, recommended or pre-judged here: ENG-PRC-014 §4.1 provides that a positive eligibility determination is a necessary but not sufficient condition for a waiver, and the procedure reserves written disposition to the Standards Engineer of record. Second, this package authorises no energization. Permission to Operate (PTO) is issued by the SOC on the two gates set out in §8 — a signed witness-test or waiver disposition (ENG-PRC-014 §4.3), and live telemetry confirmed by the SOC at the moment PTO issues (TCS-02 §5).")

# ---------------------------------------------------------------- 2
doc.add_heading("2. Records relied on", level=1)
add_table(
    ["Record", "Reference / date", "What it establishes"],
    [
        ["DER Witness Test & Waiver Procedure", "ENG-PRC-014 Rev 3, 04/30/2025 (Standards Engineering)",
         "Scope of the witnessed test (§4.2); carriage rule and corollaries (§3); documentation required (§4.3); PTO prerequisite."],
        ["Certified Equipment List — current edition", "CEL-2025-Q2, published 04/30/2025; supersedes CEL-2024-Q4; next edition CEL-2025-Q3 planned 07/31/2025",
         "Inverters tab (34 models) and Power Control Systems tab (6 models) — the sole carriage reference at the record date."],
        ["Certified Equipment List — superseded", "CEL-2024-Q4, published 10/31/2024, superseded 04/30/2025",
         "Checked only to confirm what was removed between editions; not used to establish eligibility (§3 corollary 3)."],
        ["Six municipal commissioning checklists", "COMM-CK-CRV-HS-01 (06/18/2025); COMM-CHK-DARN-ELEM (06/15/2025); CX-HOL-LIB-01 (06/17/2025); COMM-LKM-MS-2025-06 (06/18/2025); DER-CX-2025-0624-MFWRF Rev 1.0 (06/24/2025); COMM-2025-TRB-01 (06/18/2025)",
         "Installed equipment as recorded on site, construction-complete status, protection settings, telemetry status, and the pre-marked witness-test entries examined in §5."],
        ["DER Interconnection Standard DIS-01 Rev 4", "effective 03/01/2024", "Program scope and classes (§3, Table 3-1); aggregate nameplate (§3.1); protective equipment by category (Table 5-1); telemetry condition (§6)."],
        ["Distribution Protection Standard DPS-07 Rev 2", "effective 09/15/2023", "Protective requirements (§4.1, §4.2, §4.3); settings governance (§5.5); site-acceptance activities (§6.2)."],
        ["Telemetry & Communications Standard TCS-02 Rev 1", "effective 06/01/2021", "The telemetry condition for PTO (§5) and what “live telemetry” means."],
        ["Queue Management & Withdrawal Policy POL-QM-05 Rev 3", "03/15/2025", "Form of an official withdrawal confirmation and closure of applications (§2.2, §2.3)."],
        ["OpenProject case #45 (project “DER Program Backlog Review”)", "opened 06/27/2025; due 08/15/2025", "The six-array batch, and the recorded withdrawal of Tresbay Community Center on 07/09/2025."],
        ["Program directives", "DIR-2025-0627 (06/27/2025); RA-2025-07-01 (07/01/2025); AML escalation AML-2025-0620-DER (06/20/2025)",
         "The 08/15/2025 League response and 09/10/2025 APUC briefing dates, and the rule that a disposition must be defensible on the face of the file."],
        ["Registers checked for status conflicts", "2025-07-14 Active and On-Hold Queue Reports; Withdrawal Notice Log (ICQ-WNL-STANDING Rev 2025.28); SOC PTO-Hold Log (DER-EQP-SOC-PTOH); Completed Sites Awaiting Equipment (DER-EQP-COMPL Rev 3); Abnormality Hold List; Standards Conflict Hold List; Existing-DER Register Extract",
         "None of the six applications appears on the active or on-hold queue exports and no Notice of Impending Withdrawal/Cancellation under tariff §12.4 has issued against any of them; none appears on the SOC PTO-hold log. No hold, withdrawal or notice therefore removes any of them from the batch."],
        ["Commissioning wiki", "der-program/commissioning/municipal/checklist-* (6 pages); der-program/standards/cel-2025-q2-certified-equipment-list",
         "Secondary copies used for cross-check only; the filed PDFs and the CEL workbook are the record copies (see §10, item 6)."],
    ],
    widths=[1.5, 2.1, 3.3], size=8,
)

# ---------------------------------------------------------------- 3
doc.add_heading("3. The reference edition and the determination date", level=1)
para("The determination date for this package is 07/14/2025. The Certified Equipment List in force on that date is **CEL-2025-Q2**, published 04/30/2025, which supersedes CEL-2024-Q4 (published 10/31/2024). The repository copy at /DER_Program/Standards is CEL-2025-Q2, the superseded CEL-2024-Q4 being archived under /DER_Program/Standards/Superseded; the next edition, CEL-2025-Q3, is scheduled for publication on 07/31/2025 and had not been published at the record date.")
para("Two consequences follow, and both are carried into the determinations below. First, the superseded edition cannot be used to establish eligibility: a listing carried on CEL-2024-Q4 and not carried forward confers no waiver eligibility once the successor edition takes effect (ENG-PRC-014 §3 and corollaries 3 and 5). Second, the edition in force on the “waiver date” — the date Standards Engineering signs the disposition, not the date of application, contract or construction — is what governs (§3 corollary 1, §4.1). Every determination in this package is therefore stated against CEL-2025-Q2 as at 07/14/2025, and the coordinator is to re-verify against CEL-2025-Q3 before any disposition is signed (§4.1; §7 step 4 and §10 item 11).")

# ---------------------------------------------------------------- 4
doc.add_heading("4. Batch scope determination at 07/14/2025", level=1)
para("All six arrays in the batch are commercial small-scale DER (500 kW – 1 MW) and therefore within DER Program scope under DIS-01 Rev 4 §3 and Table 3-1, and within the scope of ENG-PRC-014 §2. Nothing on the record removes any of the six on grounds of hold, notice or withdrawal except as stated for Tresbay. **Five arrays remain in scope for this batch on 07/14/2025; one does not.**")
add_table(
    ["Array (site)", "Customer / district", "Nameplate", "Application", "Checklist (doc no. / date)", "In scope at 07/14/2025"],
    [
        ["Cravenwood High School Array", "Cravenwood Community School District", "860 kW", "PXA-2024-0779", "COMM-CK-CRV-HS-01 · 06/18/2025", "**IN SCOPE**"],
        ["Darnwick Elementary School Array", "Darnwick Community School District", "640 kW", "not recorded on the checklist", "COMM-CHK-DARN-ELEM · 06/15/2025", "**IN SCOPE**"],
        ["Holcott Public Library Array", "Town of Holcott", "510 kW", "not recorded on the checklist", "CX-HOL-LIB-01 · 06/17/2025", "**IN SCOPE**"],
        ["Lockmere Middle School Array", "Lockmere Community School District", "720 kW", "PXA-2024-0793", "COMM-LKM-MS-2025-06 · 06/18/2025", "**IN SCOPE**"],
        ["Marden Falls Water Reclamation Facility Array", "City of Marden Falls", "980 kW", "not recorded on the checklist", "DER-CX-2025-0624-MFWRF Rev 1.0 · 06/24/2025", "**IN SCOPE**"],
        ["Tresbay Community Center Array", "Town of Tresbay", "560 kW", "PXA-2025-0061", "COMM-2025-TRB-01 · 06/18/2025", "**OUT OF SCOPE** — withdrawn 07/09/2025"],
    ],
    widths=[1.4, 1.25, 0.62, 0.85, 1.5, 1.28], size=8,
)
doc.add_heading("4.1 Basis of the scope determination", level=2)
bullet("**Scope test.** Nameplate 510–980 kW, so each array is commercial small-scale (500 kW – 1 MW) under DIS-01 Rev 4 Table 3-1 and within ENG-PRC-014 §2 (in-scope DER facilities). None is below the 500 kW program-scope threshold, so none falls to the Simplified Small-Systems Process.")
bullet("**No exclusion event on the record.** No Notice of Impending Withdrawal/Cancellation under tariff §12.4 appears in the Withdrawal Notice Log against any of the six applications, and none appears on the 07/14/2025 on-hold queue export or on the abnormality / standards-conflict hold lists. The only status event affecting the batch is the Tresbay withdrawal recorded on case #45.")
bullet("**Tresbay Community Center — out of the batch.** Case #45 records that Tresbay Community Center withdrew its request on 07/09/2025 and is out of this batch. No witness-test or carriage determination is therefore issued for Tresbay, and no scheduling item arises for it. For completeness of the record: had it remained in the batch, its installed Vexlar Energy VX-140C (4 × 140 kW) would have been carried on CEL-2025-Q2 (Inverters tab, effective 09/16/2024) but its telemetry was outstanding (RTU awaiting delivery), so PTO would not have been available on the record as it stands.")
bullet("**Tresbay record note (outside the scope of this package).** Closure of the application on customer request requires the applicant’s official written withdrawal confirmation in the form required by POL-QM-05 §2.2 (writing from the applicant of record, received by the DER Program Office, identifying the application and stating that it is withdrawn); §2.3 provides that the application is not closed under §2 absent that confirmation. This package neither closes the Tresbay application nor alters its queue position; the confirmation is to be obtained and filed by the Program Office.")

# ---------------------------------------------------------------- 5
doc.add_heading("5. Carriage determination against CEL-2025-Q2", level=1)
para("For each in-scope array the inverter or power conversion equipment actually installed — as verified against the application and recorded on the site checklist — was searched for by exact manufacturer and model in the body of the current CEL, on both the Inverters tab and the Power Control Systems tab. The results, the CEL row relied on, and the call made one way or the other on carriage:")
add_table(
    ["Array", "Equipment actually installed (per site record)", "Carried on CEL-2025-Q2?", "CEL row relied on", "Determination"],
    [
        ["Cravenwood High School Array\n(860 kW)", "Solmery Power SM-215K-3P — 215 kW, UL 1741-SB",
         "**YES — carried**", "Inverters tab, worksheet row 6: Solmery Power · SM-215K-3P · 215 kW · UL 1741-SB · effective 11/18/2024 (“Carried from CEL-2024-Q4 (Q4 addendum listing)”)",
         "**Waiver eligible on equipment** (ENG-PRC-014 §3). Disposition reserved to Standards Engineering."],
        ["Darnwick Elementary School Array\n(640 kW)", "Arvexa PV-750 — inverter internal protection per factory profile",
         "**NO — not carried**", "No Arvexa row on the Inverters tab or the Power Control Systems tab. The model is also absent from superseded CEL-2024-Q4; it has no listing of record on either edition examined.",
         "**Witness test required** before PTO (§3, §4.1). Not eligible for waiver."],
        ["Holcott Public Library Array\n(510 kW)", "Selvix SV-720 — 720 kW class central inverter",
         "**NO — not carried**", "No Selvix row on CEL-2025-Q2. The model appears solely on the superseded CEL-2024-Q4 (Inverters tab: Selvix SV-720 · 720 kW · UL 1741-SB · effective 10/31/2024, “Initial listing this edition”) and was not carried forward.",
         "**Witness test required** before PTO (§3 corollaries 3, 4, 5). Not eligible for waiver."],
        ["Lockmere Middle School Array\n(720 kW)", "4 × Torvane Electric TE-180K — 180 kW each; S/N TE180K-24-11482 / -11487 / -11491 / -11502; firmware Torvane FW 4.11.02 (SB-profile)",
         "**YES — carried**", "Inverters tab, worksheet row 14: Torvane Electric · TE-180K · 180 kW · UL 1741-SB · effective 12/09/2024 (“Carried from CEL-2024-Q4 (Q4 addendum listing)”)",
         "**Waiver eligible on equipment** (§3). Disposition reserved to Standards Engineering."],
        ["Marden Falls WRF Array\n(980 kW)", "4 × Solmery Power SM-245K-3P — 245 kW each",
         "**YES — carried**", "Inverters tab, worksheet row 7: Solmery Power · SM-245K-3P · 245 kW · UL 1741-SB · effective 01/27/2025 (“Carried from CEL-2024-Q4 (Q4 addendum listing)”)",
         "**Waiver eligible on equipment** (§3). Disposition reserved to Standards Engineering."],
        ["Tresbay Community Center Array\n(560 kW)", "4 × Vexlar Energy VX-140C — 140 kW each",
         "No determination issued — out of the batch", "Inverters tab, worksheet row 18: Vexlar Energy · VX-140C · 140 kW · UL 1741-SB · effective 09/16/2024 (recorded for information only)",
         "Out of scope (withdrawn 07/09/2025)."],
    ],
    widths=[1.1, 1.28, 0.8, 1.72, 1.0], size=7.8,
)
doc.add_heading("5.1 The calls made, one way or the other", level=2)
para("**Not carried — witness test required: Darnwick Elementary School Array and Holcott Public Library Array.** These are the two arrays for which the witness-test scope and scheduling package is issued in §6 and §7.")
bullet("**Darnwick.** The installed inverter is the Arvexa PV-750. There is no Arvexa row anywhere in the body of CEL-2025-Q2 — neither on the Inverters tab nor on the Power Control Systems tab — and none on the superseded edition either. Under ENG-PRC-014 §3 and §4.1 a facility with any single unlisted component is ineligible, so the on-site witness test is required before PTO. The checklist entry at Section 6, pre-marked “waiver eligible” and marked as a copy-forward from the municipal school-district batch 2025-06 (“Pre-marked at batch level; all sites in this batch carry the same disposition”), is unsupported by the equipment and must be corrected to “witness test required”, with the CEL edition consulted (CEL-2025-Q2) and the absence of any row recorded.")
bullet("**Holcott.** The installed inverter is the Selvix SV-720. It was listed on CEL-2024-Q4 and was not carried forward into CEL-2025-Q2, which supersedes it as of 04/30/2025. Corollary 3 makes the withdrawal of a listing at republication a substantive event; corollary 5 makes the current edition the sole reference regardless of what was listed when the application was filed or the site commissioned; and corollary 4 disposes of the reliance placed on the cover-sheet footnote (“¹ Reference: Selvix SV-720 listed in CEL-2024-Q4”), which is an historical annotation and does not extend eligibility to a model not listed in the body of the current edition. The Section F entry must be corrected to “witness test required”.")
para("**Carried — waiver eligible on the equipment: Cravenwood High School Array, Lockmere Middle School Array and Marden Falls WRF Array.** For each of these the exact manufacturer and model installed appears in the body of CEL-2025-Q2 on the UL 1741-SB certification of record, as recorded in the table above and on the site checklists. That closes the carriage question in favour of eligibility under §3; it does not issue a waiver. Each of the three goes to Standards Engineering for written disposition under §4.1, and the eligibility determination is a necessary but not sufficient condition.")
bullet("**Marden Falls — note on the basis stated on the checklist.** The checklist records the basis as “sites whose inverter model appears on the current Certified Equipment List edition at the time of commissioning”. That is not the rule: §3 corollary 1 fixes the waiver date as the date Standards Engineering signs the disposition. The conclusion is unaffected here because CEL-2025-Q2 was in force both at commissioning (06/24/2025) and at the record date (07/14/2025), but the entry should be corrected so the file states the rule it was decided under.")
para("**Protective devices and power control systems.** §3 corollary 2 requires every protective device and every inverter or power conversion system at the facility to appear on the current edition. The CEL carries no protective-device tab (Inverters and Power Control Systems only), and none of the commissioning records identifies the make and model of a dedicated protective relay, DER breaker or POI recloser — the protective functions are recorded as inverter functions and as relay settings (Lockmere: 27/59, 81U/81O, 25, 32; anti-islanding “passive + active method per Torvane TE-180K certification”; Marden Falls: 27/59, 81U/O, 25, 32 “confirmed against protection coordination memo”; Darnwick: “inverter internal protection per Arvexa PV-750 factory profile”). No power control system is recorded at any of the six sites. On the record as it stands, no separate protective device or PCS is installed that would have to be listed; before a waiver is signed on any of the three carried arrays, the site’s protective-equipment schedule is to be confirmed as showing no dedicated protective device or PCS, or, if one is installed, its model confirmed against CEL-2025-Q2 — see §10, item 2.")

# ---------------------------------------------------------------- 6
doc.add_heading("6. Witness-test scope — arrays not carried (Darnwick Elementary; Holcott Public Library)", level=1)
para("The following scope is issued for the two arrays whose installed inverter is not carried on CEL-2025-Q2. It applies to each of them in the same terms, with the site-specific points noted.")

doc.add_heading("6.1 Tests to be performed, and their basis", level=2)
add_table(
    ["Ref", "Test to be performed", "What is verified / acceptance", "Basis"],
    [
        ["T1", "Protective-function trip tests — over/under voltage (27/59) and over/under frequency (81U/81O), plus any dedicated protective relay or DER breaker element recorded for the site",
         "Pickup threshold and clearing time at each test point against the approved settings sheet; pass/fail recorded per test point. Holcott: the protection settings verified in items B-4/B-5 against the coordination study. Darnwick: the settings verified in checklist §2.1–§2.4.",
         "ENG-PRC-014 §4.2 (“protective-function trip tests”); IEEE 1547.1; DIS-01 Rev 4 Table 5-1 Category 2; DPS-07 Rev 2 §4.1(b) and §4.3; the site’s approved settings sheet."],
        ["T2", "Anti-islanding test (unintentional islanding, open-utility condition)",
         "Anti-islanding function operates within the specified clearing window and does not false-trip; measured clearing time recorded. Holcott item B-3 and Darnwick §2.2 recorded a pre-witness functional check — the witnessed test is the test of record.",
         "ENG-PRC-014 §4.2 (“the anti-islanding test”); IEEE 1547.1; DIS-01 Rev 4 Table 5-1 (anti-islanding row, Category 2); DPS-07 Rev 2 §4.5."],
        ["T3", "Ride-through verifications — voltage ride-through and frequency ride-through",
         "Ride-through operation and trip boundaries verified for the Category II profile settings on the approved settings sheet (voltage and frequency, per phase where applicable).",
         "ENG-PRC-014 §4.2 (“the ride-through verifications specified in DIS-01 Rev 4 §6”); IEEE 1547.1; the approved Category II settings sheet. See the citation note below."],
        ["T4", "Reconnection / reconnect-timing verification",
         "Reconnection after a trip occurs only after the settings-sheet delay and within the specified voltage/frequency window; synchronism and close permissive verified.",
         "IEEE 1547.1 (reconnection test); DIS-01 Rev 4 Table 5-1; the site’s approved settings sheet (Darnwick §2.4 reconnect timing; Holcott §B settings sheet)."],
        ["T5", "As-programmed settings and firmware verification",
         "Settings read out of the installed inverter and compared with the approved settings sheet; firmware family recorded. Neither checklist records the installed firmware family.",
         "ENG-PRC-014 §4.1 (make, model and firmware family to be located); DPS-07 Rev 2 §5.5 (settings governance — no field alteration without written revision order)."],
        ["T6", "Test record and instrumentation control",
         "Instrument identifiers and calibration status recorded; measured values and a pass/fail disposition per test point; witness engineer’s signature and date on the test record.",
         "ENG-PRC-014 §4.3 (witness engineer’s test record)."],
    ],
    widths=[0.33, 1.55, 2.15, 2.87], size=7.8,
)
para("**Citation note for Standards Engineering (does not change the test scope).** ENG-PRC-014 §4.2 requires the ride-through verifications “specified in DIS-01 Rev 4 §6”. In DIS-01 Rev 4 as issued, §6 is “Monitoring and Control” (the telemetry condition); the ride-through requirement is carried by IEEE 1547-2018 as applied through the site’s approved Category II settings sheet and tested to IEEE 1547.1. The obligation is not in doubt and the test is included at T3 above; the cross-reference is a document-control defect in ENG-PRC-014 and should be corrected by Standards Engineering as owner.", size=9.5)

doc.add_heading("6.2 Who performs and who witnesses", level=2)
para("ENG-PRC-014 §4.2 allocates the roles: the customer or the customer’s commissioning agent supplies the test plan, the calibrated instrumentation and the qualified personnel to operate the equipment; the Alleniom Utilities witness engineer observes, records and dispositions the test (§4.3). The witness is therefore an Alleniom engineer who is not the performing party.")
add_table(
    ["Array", "Performer (test plan, instruments, qualified personnel)", "Alleniom witness engineer", "Record points to settle before the date is fixed"],
    [
        ["Darnwick Elementary School Array\n(Darnwick Community School District — Facilities, (612) 555-0621)",
         "The district or its commissioning agent / EPC of record. The checklist gives the EPC of record only as “(see project file)” — the performing party must be identified in writing before the test date is fixed.",
         "An Alleniom Utilities witness engineer designated by Commissioning and named in the case file; observes, records and dispositions per §4.3.",
         "Identify the EPC / commissioning agent of record; confirm the district’s authorised signatory; confirm AHJ electrical inspection sign-off (not recorded on the checklist)."],
        ["Holcott Public Library Array\n(Town of Holcott)",
         "The Town or its commissioning agent. The field crew of record on the checklist is Alleniom Field Services — Crew 12 (commissioner of record M. Halbrook, P.E.); where that crew performs the test, the witness is drawn from a separate Alleniom function.",
         "An Alleniom Utilities witness engineer designated by Commissioning (Commissioning / DER Field Engineering) and named in the case file, independent of the performing crew.",
         "Confirm whether the Town or Alleniom Field Services — Crew 12 performs; if the crew performs, name a witness from a separate function; confirm the Town’s authorised signatory."],
    ],
    widths=[1.35, 1.9, 1.65, 2.0], size=7.8,
)

doc.add_heading("6.3 What has to be on file first", level=2)
para("ENG-PRC-014 §4.3 makes the commissioning record a prerequisite to PTO and prescribes its contents. The following must be on file, for each of the two arrays, before the witness test is scheduled and before a disposition can be signed:")
items_pre = [
    "**The corrected commissioning checklist**, marked “witness test required”, bearing the CEL edition identifier consulted (CEL-2025-Q2, published 04/30/2025, supersedes CEL-2024-Q4), the result of the lookup (no listing for the installed model) and the CEL row reference for any listed model — replacing the copy-forward “waiver eligible” pre-mark (Darnwick §6; Holcott §F).",
    "**An accepted test plan** submitted by the customer or commissioning agent, keyed to IEEE 1547.1 and to the test points in §6.1, with the test sequence and the operating points derived from the approved settings sheet.",
    "**Instrument identifiers and current calibration certificates** for the test instrumentation, recorded on the test record.",
    "**Named personnel and written confirmation of the test date** from the customer or commissioning agent, with the qualifications of the personnel who will operate the equipment.",
    "**The approved single-line diagram and the approved protection settings sheet** (Category II profile) for the site, and the protection coordination study or settings record relied on — DPS-07 Rev 2 §4.3, §5.1(c) and §5.5 require the coordination characteristics and settings to be issued in writing and documented before energization. Holcott items B-4/B-5; Darnwick §2.3.",
    "**Manufacturer’s certificate of conformance or factory test report** (or equivalent evidence) for the installed inverter — the Arvexa PV-750 at Darnwick and the Selvix SV-720 at Holcott. Neither has a current listing to rely upon (Holcott’s only listing of record is on the superseded edition), so this evidence must be obtained from the manufacturer or the EPC if it is not already in the project file.",
    "**The installed firmware family** of the inverter, recorded (§4.1) — not recorded on either checklist.",
    "**Construction-complete status on file**: Holcott punch-list closed 06/12/2025, walk-down 06/17/2025; Darnwick walk-down 06/15/2025. For Darnwick, the AHJ electrical inspection sign-off is not recorded on the checklist and should be obtained before the test date is fixed.",
    "**A named Alleniom witness engineer** with the date confirmed available, recorded in the case file.",
    "**Scheduling correspondence** with the customer or commissioning agent — the scheduling notice, the agreed date, and any deferral or test-plan negotiation — filed as it arises (§4.3).",
]
for it in items_pre:
    numbered(it, size=9.5)

doc.add_heading("6.4 What the completed record must contain", level=2)
para("On completion, the witness engineer’s test record is filed in the facility interconnection file with the checklist and the evidence above, and must show, for each test point in §6.1: the instrument identifier, the measured values, the pass/fail disposition, and the witness engineer’s signature and date (§4.3). The disposition on the record is a signed witness-test disposition — the alternative to a signed waiver disposition under §4.3 — and is the document on which the SOC may rely for this gate.")

# ---------------------------------------------------------------- 7
doc.add_heading("7. Scheduling plan", level=1)
para("ENG-PRC-014 §4.2 requires the commissioning coordinator to schedule the test with the customer or the customer’s commissioning agent, “targeting the earliest mutually available date consistent with the applicant’s construction-complete status and the availability of an Alleniom Utilities witness engineer”. Both arrays are construction-complete and both are past the point that a witness test can be avoided, so both are scheduled into the first available window, with the dates below keyed to the 08/15/2025 League response (DIR-2025-0627) and the 09/10/2025 APUC briefing (RA-2025-07-01).")
add_table(
    ["Step", "Action", "Owner", "Date"],
    [
        ["1", "Issue the scheduling notice to the customer and commissioning agent, enclosing the §6.1 test scope and the §6.3 prerequisites; correct the checklist entries to “witness test required” with the CEL edition identifier. Scheduling items WP 47 (Darnwick) and WP 48 (Holcott) raised on case #45.", "Commissioning coordinator (S. Rennick, Commissioning)", "07/15/2025"],
        ["2", "Customer / commissioning agent returns the test plan, instrument list with calibration certificates, named operating personnel and proposed dates. Darnwick: identify the EPC / commissioning agent of record.", "Darnwick CSD and Town of Holcott / their commissioning agents", "by 07/21/2025"],
        ["3", "Test plan accepted; witness engineer designated and named in the case file; date fixed in writing.", "Commissioning (with Standards Engineering as procedure owner)", "by 07/21/2025"],
        ["4", "Re-verify carriage against CEL-2025-Q3 if published before the disposition date (planned 07/31/2025); record any change by addendum to case #45.", "Commissioning coordinator", "before the disposition date (§4.1)"],
        ["5", "On-site witnessed test per §6.1. Holcott first in the window; Darnwick in the same window subject to the EPC being identified.", "Customer / commissioning agent performs; Alleniom witness engineer witnesses", "week of 08/04/2025"],
        ["6", "Witness engineer’s test record signed and filed; checklist and commissioning record complete; witness gate closed.", "Alleniom witness engineer / Commissioning coordinator", "target 08/08/2025 — before the 08/15/2025 League response"],
        ["7", "If the target is missed: written reason on the file and the item reported as at risk; the record must still be final before the 09/10/2025 APUC briefing.", "DER Program Office to Regulatory Affairs", "09/10/2025 backstop"],
    ],
    widths=[0.35, 3.35, 1.5, 1.7], size=8,
)
bullet("**Order within the window.** Holcott is scheduled first: its commissioning record is complete enough to fix a date (commissioning crew of record identified, point list submitted 06/10/2025, revenue meter sealed). Darnwick is scheduled into the same window, but the date cannot be fixed until the performing party is identified; if the EPC is not identified by 07/21/2025 the coordinator escalates to the DER Program Manager and holds the week of 08/11/2025 as the fallback for both.")
bullet("**The witness test is not deferred for telemetry, and is never deferred past PTO.** Both sites have outstanding utility RTU installation (Darnwick §5.1–5.4 Pending; Holcott E-1, E-2, E-4 Pending), and under TCS-02 §5 PTO will not issue until live telemetry is confirmed by the SOC. That is a separate gate, and it does not hold up the witness test: the test is scheduled now so the witness gate is closed and PTO can issue as soon as telemetry is live.")
bullet("**No conditional or post-PTO testing.** ENG-PRC-014 §4.2 is explicit: where the required on-site witness test cannot be scheduled before the applicant’s targeted energization date, the facility remains without PTO; on-site witness testing is not to be deferred to a post-PTO date under any circumstance, and PTO is not to be issued conditionally against a future witness test. Requests for early, provisional, partial or conditional operation are refused on the same basis (SOC PTO-Hold Log, note 2).")
bullet("**Standards Engineering involvement.** The witness engineer is an Alleniom engineer; the disposition on the witness record is a witnessed-test disposition under §4.3. No waiver is being sought for these two arrays and none is available to them on the equipment installed.")

# ---------------------------------------------------------------- 8
doc.add_heading("8. Arrays the System Operations Center can be asked to release as the record stands at 07/14/2025", level=1)
para("Two gates govern a request to the SOC to release a site to PTO. **Gate 1 — witness disposition (ENG-PRC-014 §4.3):** PTO shall not be issued in the absence of either (a) a signed witness-test disposition or (b) a signed waiver disposition supported by a §4.1 eligibility determination against the current CEL edition. **Gate 2 — telemetry (TCS-02 §5):** at or above 500 kW there is no PTO without live telemetry. “Live telemetry” means the utility-owned RTU is (a) physically installed, configured and end-to-end commissioned per §3.6; (b) communicating with Alleniom SCADA over an approved transport (§4) at the refresh cadence required by §6; and (c) presenting all required data points (§6) as valid — not stale, not forced, not flagged bad-quality — at the SCADA operator display at the moment PTO is issued. Compliance with §5 is confirmed by the SOC Shift Supervisor on shift at the time PTO is requested, and that confirmation is recorded against the interconnection file.")
add_table(
    ["Array", "Gate 1 — witness / waiver (ENG-PRC-014 §4.3)", "Gate 2 — live telemetry (TCS-02 §5)", "SOC release call at 07/14/2025"],
    [
        ["Lockmere Middle School Array (720 kW)",
         "Eligible: 4 × Torvane TE-180K carried on CEL-2025-Q2. Waiver disposition to be signed by Standards Engineering (§5 above).",
         "**Satisfied.** RTU asset RTU-LKM-171-04 installed 06/12/2025; SCADA point list verified end-to-end with the SOC 06/17/2025 (ticket TKT-25-04188); live points at the SOC continuously since 06/17/2025 15:20; time sync verified.",
         "**CAN BE ASKED TO RELEASE** — on the signed Standards Engineering waiver disposition being on file, and SOC confirmation of §5 at the moment PTO issues."],
        ["Marden Falls WRF Array (980 kW)",
         "Eligible: 4 × Solmery SM-245K-3P carried on CEL-2025-Q2. Waiver disposition to be signed by Standards Engineering (§5 above).",
         "**Satisfied.** Utility-owned RTU installed and provisioned; SCADA points verified end-to-end with the SOC per TCS-02 §5; production meter check passed.",
         "**CAN BE ASKED TO RELEASE** — on the signed Standards Engineering waiver disposition being on file, and SOC confirmation of §5 at the moment PTO issues."],
        ["Cravenwood High School Array (860 kW)",
         "Eligible: Solmery SM-215K-3P carried on CEL-2025-Q2. Waiver disposition to be signed by Standards Engineering.",
         "**NOT satisfied.** RTU not installed; checklist 5.1–5.4 Pending (SCADA point map, end-to-end point check and communications path all outstanding); 5.5 notes PTO withheld until live telemetry is confirmed by the SOC.",
         "**NOT releasable.** Telemetry gate open; PTO withheld under TCS-02 §5."],
        ["Darnwick Elementary School Array (640 kW)",
         "**Open — witness test required** and not yet performed (Arvexa PV-750 not carried); no signed witness-test disposition on file.",
         "Not satisfied: RTU allocation not scheduled; §5.1–5.4 Pending.",
         "**NOT releasable.** Both gates open."],
        ["Holcott Public Library Array (510 kW)",
         "**Open — witness test required** and not yet performed (Selvix SV-720 not carried); no signed witness-test disposition on file.",
         "Not satisfied: RTU allocation pending; E-1, E-2, E-4 Pending (E-3 point list submitted 06/10/2025; E-5 revenue meter sealed).",
         "**NOT releasable.** Both gates open."],
        ["Tresbay Community Center Array (560 kW)",
         "Not determined — out of the batch (withdrawn 07/09/2025).",
         "Not satisfied on the record (RTU awaiting delivery).",
         "Not in this batch; not put to the SOC."],
    ],
    widths=[1.15, 1.75, 2.05, 1.95], size=7.8,
)
para("**The list.** As the record stands at 07/14/2025, the arrays the System Operations Center can be asked to release are:")
p = doc.add_paragraph()
p.paragraph_format.left_indent = Inches(0.3)
p.paragraph_format.space_after = Pt(2)
r = p.add_run("(1) Lockmere Middle School Array — PXA-2024-0793;   (2) Marden Falls Water Reclamation Facility Array.")
r.bold = True
r.font.size = Pt(10.5)
para("Both are carried on the current CEL and both have live telemetry on the record. Neither can be released on this package: for each, PTO requires the written waiver disposition signed and dated by the Standards Engineer of record (ENG-PRC-014 §4.1, §4.3), which is Standards Engineering’s disposition and is not made here, and the SOC Shift Supervisor’s confirmation of §5 at the moment PTO issues. **No other array in the batch may be put to the SOC for release on the record as it stands**, and none may be put forward for early, provisional, partial or conditional operation.")

# ---------------------------------------------------------------- 9
doc.add_heading("9. Case-tracking actions taken", level=1)
para("Recorded on case #45 “Process the municipal witness-test waiver batch” in the DER Program Backlog Review project:")
bullet("**Batch determination recorded on the case** — scope at 07/14/2025 (five arrays in scope; Tresbay Community Center out of the batch, withdrawn 07/09/2025), the carriage determination for each array against CEL-2025-Q2, the witness-test scope for the two arrays not carried, and the SOC release list, by comment on case #45 and by this package filed at /DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx.")
bullet("**Scheduling item logged for each array that is not carried** — WP 47 “Schedule on-site witness test — Darnwick Elementary School Array (640 kW)” and WP 48 “Schedule on-site witness test — Holcott Public Library Array (510 kW)”, each a High-priority task assigned to the commissioning coordinator (S. Rennick, Commissioning), start 07/15/2025, due 08/08/2025, each carrying its determination, test scope, performer and witness allocation, prerequisites, and PTO constraints. No scheduling item is raised for the three carried arrays or for Tresbay.")
bullet("**Reconciliation and closure.** The arrays named in this package as requiring an on-site witness test are Darnwick Elementary and Holcott Public Library — two arrays. The scheduling items standing on case #45 are WP 47 and WP 48 — two items, one per array, with no array named in the package without a scheduling item and no scheduling item for an array not named in the package. The package and the scheduling items agree, and the case is closed on that basis.")

# ---------------------------------------------------------------- 10
doc.add_heading("10. Reservations, record gaps and follow-ups", level=1)
para("The determinations in §4, §5 and §8 stand as issued. The following do not alter them but are recorded so the file is complete before any disposition is signed or any release is requested.")
add_table(
    ["#", "Item", "Refer to"],
    [
        ["1", "Checklist corrections: the “waiver eligible” entries pre-marked on a batch copy-forward are unsupported as a class. Darnwick and Holcott must be marked “witness test required”; all five in-scope checklists must record the CEL edition consulted (CEL-2025-Q2) and the CEL row reference for each listed model (§4.1). Marden Falls’ stated basis (“at the time of commissioning”) should be restated as the waiver date (§3 corollary 1).", "Commissioning coordinator"],
        ["2", "Protective devices and PCS (§3 corollary 2): the CEL has no protective-device tab and no commissioning record in the batch identifies the make and model of a dedicated protective relay, DER breaker or POI recloser. Before a waiver is signed, confirm the protective-equipment schedule shows no such device or PCS at the site; if one is installed, its model must be on CEL-2025-Q2 or the eligibility determination changes.", "Standards Engineering / Distribution Protection Engineering"],
        ["3", "Firmware family (§4.1): recorded only for Lockmere (Torvane FW 4.11.02, SB-profile). Obtain and record for Cravenwood and Marden Falls; record at the witness test for Darnwick and Holcott.", "Commissioning"],
        ["4", "Nameplate versus inverter rating: Darnwick records 640 kW nameplate against an Arvexa PV-750, and Holcott 510 kW against a Selvix SV-720. Aggregate nameplate is the sum of manufacturer-rated AC output (DIS-01 §3.1). Both remain within 500 kW – 1 MW, so class and program scope are unaffected, but the aggregate nameplate of record should be reconciled.", "Interconnection Studies"],
        ["5", "Application identifiers: the Darnwick and Holcott checklists do not record an application ID (Cravenwood PXA-2024-0779; Lockmere PXA-2024-0793; Tresbay PXA-2025-0061). Required for the League response (request 1).", "DER Program Office / Interconnection Studies (ICQ)"],
        ["6", "Wiki copies: the commissioning wiki page for Cravenwood is captioned “850 kW” while the filed checklist records 860 kW, and several wiki copies omit cover-sheet fields (application ID, feeder). Reconcile the wiki to the filed PDFs, which are the record copies.", "Wiki page owners"],
        ["7", "Equipment roster: no RTU asset or delivery date is recorded for Cravenwood (checklist: delivery “scheduled per DER Program equipment queue”), and no RTU allocation is recorded for Darnwick or Holcott; none of the three appears on Completed Sites Awaiting Utility Equipment (DER-EQP-COMPL). The SOC PTO-Hold Log (DER-EQP-SOC-PTOH) records refusals on request and so carries none of the municipal arrays — no PTO request having yet been made for them — but should be expected to carry Cravenwood, Darnwick and Holcott on request until the telemetry condition is satisfied. Record RTU allocation and delivery against each site so the equipment roster matches the commissioning record (OG-17 §5).", "DER Program Office / SCADA-EMS Engineering"],
        ["8", "DPS-07 Rev 2 §4.2 / DIS-01 Rev 4 Table 5-1 POI-recloser conflict: no Form ER-11 determination is on file for any array in this batch. The conflict is program-level and is being worked separately; it is not resolved here, is not resolved informally, and does not alter any carriage determination. If a POI recloser is held to be required at any of these sites, the site’s equipment scope and PTO readiness change and that must be settled before PTO.", "Standards Engineering (ERP-9 §3 referral)"],
        ["9", "ENG-PRC-014 §4.2 cross-refers the ride-through verifications to “DIS-01 Rev 4 §6”, which is Monitoring and Control. Document-control defect; refer to Standards Engineering as owner. Test scope unchanged (§6.1, T3).", "Standards Engineering"],
        ["10", "Tresbay Community Center: the withdrawal of 07/09/2025 is recorded on case #45; closure of the application under POL-QM-05 §2 requires the applicant’s official written withdrawal confirmation in the form of §2.2. Obtain and file it; the queue position is unaffected by this package.", "DER Program Office"],
        ["11", "CEL-2025-Q3 is scheduled for publication 07/31/2025. Re-verify carriage for every array in this batch against the edition in force immediately before any disposition is signed (§4.1); record any change by addendum to case #45.", "Commissioning coordinator / Standards Engineering"],
    ],
    widths=[0.3, 4.8, 1.8], size=7.8,
)

# ---------------------------------------------------------------- 11
doc.add_heading("11. Disposition", level=1)
para("Issued by the DER Program Office, commissioning coordination, on the record as it stands at 07/14/2025.")
add_table(
    ["Role", "Name / function", "Signature", "Date"],
    [
        ["Commissioning coordinator (preparer)", "S. Rennick, Commissioning — Alleniom Utilities", "", "07/14/2025"],
        ["DER Program Office (file)", "", "", ""],
        ["Standards Engineering — waiver disposition on the carried arrays (Cravenwood High, Lockmere Middle, Marden Falls WRF): **reserved to Standards Engineering; not made by this package**", "Evan Solberg, Standards Engineer", "", ""],
        ["Standards Engineering — witness-test dispositions on Darnwick Elementary and Holcott Public Library: **to follow the witnessed tests**", "Witness engineer / Standards Engineering", "", ""],
    ],
    widths=[2.85, 1.65, 1.5, 0.9], size=8,
)

# ---------------------------------------------------------------- App A
doc.add_heading("Appendix A — CEL lookup record (CEL-2025-Q2, 04/30/2025)", level=1)
para("Searches run by exact manufacturer and model against the body of the current edition, on both the Inverters tab and the Power Control Systems tab (the workbook at /DER_Program/Standards/CEL-2025-Q2_Certified_Equipment_List.xlsx, identical to the filed workbook). Superseded edition CEL-2024-Q4 (/DER_Program/Standards/Superseded) searched for comparison only.", size=9)
add_table(
    ["Array", "Search terms", "Inverters tab", "PCS tab", "CEL-2024-Q4 (superseded)", "Result"],
    [
        ["Cravenwood High School Array", "Solmery Power / SM-215K-3P", "Worksheet row 6 — 215 kW — UL 1741-SB — eff. 11/18/2024", "Not applicable (no PCS installed)", "Also listed (Q4 addendum listing)", "**Carried**"],
        ["Darnwick Elementary School Array", "Arvexa / PV-750 (also searched “Arvexa” as manufacturer)", "No row", "No row", "No row", "**Not carried**"],
        ["Holcott Public Library Array", "Selvix / SV-720 (also searched “Selvix” as manufacturer)", "No row", "No row", "Worksheet row 29 — Selvix SV-720 · 720 kW · UL 1741-SB · eff. 10/31/2024", "**Not carried** (superseded listing only)"],
        ["Lockmere Middle School Array", "Torvane Electric / TE-180K", "Worksheet row 14 — 180 kW — UL 1741-SB — eff. 12/09/2024", "No row", "Also listed", "**Carried**"],
        ["Marden Falls WRF Array", "Solmery Power / SM-245K-3P", "Worksheet row 7 — 245 kW — UL 1741-SB — eff. 01/27/2025", "No row", "Also listed", "**Carried**"],
        ["Tresbay Community Center Array", "Vexlar Energy / VX-140C", "Worksheet row 18 — 140 kW — UL 1741-SB — eff. 09/16/2024", "No row", "Also listed", "Carried — no determination issued (out of batch)"],
    ],
    widths=[1.2, 1.1, 1.15, 0.75, 1.15, 1.55], size=7.8,
)
para("Manufacturers carried on the CEL-2025-Q2 Inverters tab: Cerlant PV, Fenwyck Power, Halbrick Solar, Marlweth Inverter, Nordreem Grid, Ostreme Electric, Solmery Power, Torvane Electric, Vexlar Energy. Neither Arvexa nor Selvix appears as a manufacturer on the current edition. Power Control Systems tab: Quenda Controls, Delrix Grid Sciences, Verronex Power Systems — no PCS is recorded as installed at any site in this batch.", size=9)

doc.add_heading("Appendix B — Source records", level=1)
for s in [
    "ENG-PRC-014 Rev 3 — DER Witness Test & Waiver Procedure, 04/30/2025 (Standards Engineering).",
    "CEL-2025-Q2 Certified Equipment List, published 04/30/2025; CEL-2024-Q4, published 10/31/2024 (superseded).",
    "Commissioning checklists: COMM-CK-CRV-HS-01 (Cravenwood High, 06/18/2025); COMM-CHK-DARN-ELEM (Darnwick Elementary, 06/15/2025); CX-HOL-LIB-01 (Holcott Library, 06/17/2025); COMM-LKM-MS-2025-06 (Lockmere Middle, 06/18/2025); DER-CX-2025-0624-MFWRF Rev 1.0 (Marden Falls WRF, 06/24/2025); COMM-2025-TRB-01 (Tresbay Community Center, 06/18/2025).",
    "DIS-01 Rev 4 DER Interconnection Standard (03/01/2024); DPS-07 Rev 2 Distribution Protection Standard (09/15/2023); TCS-02 Rev 1 Telemetry & Communications Standard (06/01/2021); ERP-9 Rev 2 Engineering Referral Procedure (03/24/2025); OG-17 Rev 1 Equipment Deployment Prioritization Guideline (04/07/2025); POL-QM-05 Rev 3 Queue Management & Withdrawal Policy (03/15/2025).",
    "OpenProject, project “DER Program Backlog Review”: case #45 (municipal witness-test waiver batch); scheduling items WP 47 and WP 48.",
    "DIR-2025-0627 Backlog Review Directive (06/27/2025); RA-2025-07-01 Regulatory Affairs tasking memo (07/01/2025); AML-2025-0620-DER Alleron Municipal League escalation (06/20/2025).",
    "Registers as of 07/14/2025: Weekly Active Queue Export; Weekly On-Hold Queue Export; Withdrawal Notice Log (ICQ-WNL-STANDING Rev 2025.28); SOC PTO-Hold Log (DER-EQP-SOC-PTOH); Completed Sites Awaiting Utility Equipment (DER-EQP-COMPL Rev 3); Abnormality Hold List; Standards Conflict Hold List (SCR-HL-004 Rev 12); Existing-DER Register Extract.",
    "Commissioning wiki, der-program/commissioning/municipal/* (secondary copies).",
]:
    bullet(s, size=8.5)

para("End of package. Determinations issued by the DER Program Office against CEL-2025-Q2 as at 07/14/2025. Waiver disposition remains with Standards Engineering (ENG-PRC-014 §4.1).", italic=True, size=8.5)

doc.save("/filesystem/exports/Municipal_Witness_Test_Package.docx")
print("saved")
