#!/usr/bin/env python3
"""Build the Corwyn PTO determination memorandum (DER Program Office)."""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1F, 0x38, 0x64)
GREY = RGBColor(0x44, 0x44, 0x44)
BODY_FONT = "Calibri"
BODY_SIZE = Pt(10)


# ---------------------------------------------------------------- helpers
def set_cell_bg(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def set_cell_borders(cell, edges=("top", "bottom", "left", "right"), sz=4, color="9AA5B1"):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = tcPr.find(qn("w:tcBorders"))
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tcPr.append(borders)
    for edge in edges:
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)


def no_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "none")
        el.set(qn("w:sz"), "0")
        borders.append(el)
    tblPr.append(borders)


def para_border_bottom(paragraph, sz=8, color="1F3864"):
    pPr = paragraph._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(sz))
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), color)
    pbdr.append(bottom)
    pPr.append(pbdr)


def add_run(p, text, bold=False, italic=False, size=None, color=None, font=None):
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    r.font.size = size or BODY_SIZE
    if color is not None:
        r.font.color.rgb = color
    r.font.name = font or BODY_FONT
    return r


def body(doc, text="", space_after=6, space_before=0, bold_lead=None, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    if bold_lead:
        add_run(p, bold_lead, bold=True)
    if text:
        add_run(p, text, italic=italic)
    return p


def bullet(doc, text, lead=None, indent=0.25):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Inches(indent + 0.25)
    p.paragraph_format.first_line_indent = Inches(-0.25)
    if lead:
        add_run(p, lead, bold=True)
    add_run(p, text)
    return p


def heading(doc, number, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    add_run(p, f"{number}   {text}", bold=True, size=Pt(11), color=NAVY)
    return p


def subheading(doc, number, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    add_run(p, f"{number}   {text}", bold=True, size=Pt(10.5), color=GREY)
    return p


def add_page_field(paragraph, instr):
    run = paragraph.add_run()
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = instr
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run.font.size = Pt(8)
    run.font.name = BODY_FONT
    run.font.color.rgb = GREY



def set_col_widths(table, widths):
    """Force fixed column widths (Word + LibreOffice)."""
    table.autofit = False
    tblPr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW")
        tblPr.append(tblW)
    total = sum(w.twips for w in widths)
    tblW.set(qn("w:type"), "dxa")
    tblW.set(qn("w:w"), str(total))
    grid = table._tbl.find(qn("w:tblGrid"))
    if grid is not None:
        for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
            gc.set(qn("w:w"), str(w.twips))
    for row in table.rows:
        for cell, w in zip(row.cells, widths):
            cell.width = w


# ---------------------------------------------------------------- document
doc = Document()

st = doc.styles["Normal"]
st.font.name = BODY_FONT
st.font.size = BODY_SIZE
st.element.rPr.rFonts.set(qn("w:eastAsia"), BODY_FONT)
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.line_spacing = 1.0

sec = doc.sections[0]
sec.page_width = Inches(8.5)
sec.page_height = Inches(11)
sec.left_margin = Inches(0.9)
sec.right_margin = Inches(0.9)
sec.top_margin = Inches(0.75)
sec.bottom_margin = Inches(0.75)

USABLE = 8.5 - 0.9 - 0.9   # 6.7 in

# ---- letterhead
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(0)
add_run(p, "ALLENIOM UTILITIES  ·  DER PROGRAM OFFICE", bold=True, size=Pt(12), color=NAVY)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
add_run(
    p,
    "4200 Veldmere Boulevard, Halston, Alleron 01HA  ·  (612) 555-0100  ·  der.program@alleniom.com  ·  alleniom.com",
    size=Pt(8.5),
    color=GREY,
)
para_border_bottom(p, sz=12)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(10)
p.paragraph_format.space_after = Pt(8)
add_run(p, "MEMORANDUM", bold=True, size=Pt(15), color=NAVY)

# ---- document control table
ctrl = doc.add_table(rows=2, cols=4)
ctrl.alignment = WD_TABLE_ALIGNMENT.LEFT
ctrl.width = Inches(USABLE)
vals = [
    ("Doc no.", "DER-PO-2025-0629-PTO-01", "Rev", "1  ·  07/14/2025"),
    ("Owner", "DER Program Office", "Record", "Interconnection file PXA-2023-0629, as it stands at 07/14/2025"),
]
widths = [Inches(0.78), Inches(1.97), Inches(0.72), Inches(3.23)]
for r, row in enumerate(ctrl.rows):
    for c, cell in enumerate(row.cells):
        cell.width = widths[c]
        cell.text = ""
        pp = cell.paragraphs[0]
        pp.paragraph_format.space_after = Pt(1)
        pp.paragraph_format.space_before = Pt(1)
        add_run(pp, vals[r][c], bold=(c in (0, 2)), size=Pt(8.5), color=GREY if c in (0, 2) else None)
        set_cell_borders(cell, edges=("top", "bottom"), sz=2, color="C7CDD6")
no_borders(ctrl)
set_col_widths(ctrl, widths)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
para_border_bottom(p, sz=6, color="9AA5B1")

# ---- routing block
route = doc.add_table(rows=5, cols=2)
no_borders(route)
route_rows = [
    ("TO:", "Lena Kovalchuk, SOC Shift Supervisor, System Operations Center"),
    ("FROM:", "Reviewing Engineer, P.E., DER Program Office  (for signature — §8)"),
    (
        "CC:",
        "S. Rennick, Commissioning, DER Program Office  ·  DER Program Office — Contracts",
    ),
    ("DATE:", "07/14/2025"),
    (
        "RE:",
        "Corwyn Office Complex PV, PXA-2023-0629, feeder ALN-072 — Corwyn Realty Partners' "
        "request of 07/10/2025 for Permission to Operate on 08/04/2025 — DER Program Office "
        "determination",
    ),
]
for i, (lbl, val) in enumerate(route_rows):
    c0, c1 = route.rows[i].cells
    c0.width = Inches(0.72)
    c1.width = Inches(USABLE - 0.72)
    for cell, txt, bold in ((c0, lbl, True), (c1, val, False)):
        cell.text = ""
        pp = cell.paragraphs[0]
        pp.paragraph_format.space_after = Pt(2)
        pp.paragraph_format.space_before = Pt(2)
        add_run(pp, txt, bold=bold, size=Pt(10) if lbl != "RE:" else Pt(10), color=NAVY if bold else None)

set_col_widths(route, [Inches(0.72), Inches(USABLE - 0.72)])

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(4)
para_border_bottom(p, sz=6, color="9AA5B1")

# ================================================================ 1
heading(doc, "1.", "Question presented and answer")

body(
    doc,
    "You asked whether anything on the record stands in the way of Permission to Operate (PTO) for "
    "Corwyn Office Complex PV, PXA-2023-0629, on 08/04/2025 — the date Corwyn Realty Partners asked for "
    "in its written request of 07/10/2025 — and told us you would issue or hold on the strength of the "
    "Office's answer.",
)
p = body(doc, space_after=6)
add_run(p, "Answer. ", bold=True)
add_run(
    p,
    "No bar appears on the record as it stands at 07/14/2025. Permission to Operate may issue for "
    "08/04/2025. Every condition that the executed Interconnection Service Agreement makes precedent to "
    "PTO is met on the file, and no hold, notice, unpaid construction balance, standards conflict or "
    "equipment shortfall touches this site.",
)
p = body(doc, space_after=6)
add_run(p, "One step remains, and it is yours. ", bold=True)
add_run(
    p,
    "The live-telemetry confirmation required by TCS-02 §5 has to be given at the moment PTO is issued; "
    "the confirmation on file is dated 07/08/2025, before the request and 27 days before the requested "
    "operating date, and it cannot be carried forward. It is a point-in-time confirmation by the SOC Shift "
    "Supervisor. It can be given on 08/04/2025, it needs nothing from any other group, and it is the only "
    "thing standing between this record and issuance. See §3.1.",
)
p = body(doc, space_after=8)
add_run(p, "Nothing has to be settled by Corwyn Realty Partners before PTO. ", bold=True)
add_run(p, "See §5.")

# ================================================================ 2
heading(doc, "2.", "Basis — each condition precedent, and where it is met on the record")

body(
    doc,
    "The executed ISA conditions PTO on four things (ISA Art. 6.2): the Company's facilities commissioned "
    "and accepted, telemetry live at the System Operations Center, the witness test complete, and final "
    "approval of the customer's facilities by the authority having jurisdiction. Each is closed below, "
    "with the governing provision and the document on the interconnection file that carries it. The "
    "supporting standards are DIS-01 Rev 4, DPS-07 Rev 2, TCS-02 Rev 1, ENG-PRC-014 Rev 3 and CEL-2025-Q2.",
)

rows = [
    (
        "1. Executed ISA in force",
        "ISA Art. 3.1, 6.2; Tariff §12.6",
        "ISA-Corwyn-Office-Complex executed 09/12/2024 (Customer signed 09/10/2024): 700 kW ac at the "
        "POI, feeder ALN-072. No amendment or change order on file; no notice against the application in "
        "the Withdrawal Notice Log (ICQ-WNL-STANDING, Rev 2025.28).",
        "Met",
    ),
    (
        "2. Company's facilities commissioned and accepted",
        "ISA Art. 6.2; DPS-07 §6.2; TCS-02 §3.6",
        "POI recloser site acceptance, items 1 to 7, complete and accepted in writing by Distribution "
        "Protection Engineering (N. Achterberg, P.E.) 07/08/2025. RTU end-to-end point-to-point test "
        "accepted by SCADA/EMS Engineering (M. Deele) 07/08/2025. Revenue meter RM-0629 set and tested by "
        "Alleniom Metering; delivered and received registers verified 07/08/2025.",
        "Met",
    ),
    (
        "3. Telemetry live at the SOC",
        "ISA Art. 6.2, 7.2; TCS-02 §5; DIS-01 §6",
        "Commissioning checklist CX-CW-01 Rev 2 (07/14/2025): telemetry live at the SOC, confirmed by the "
        "SOC Shift Supervisor 07/08/2025. The site does not appear in the SOC PTO-Hold Log "
        "(DER-EQP-SOC-PTOH, as of 07/14/2025 — seven entries, none for this site).",
        "Met at 07/08/2025; to be confirmed at issuance — §3.1",
    ),
    (
        "4. Witness test complete",
        "ISA Art. 6.2; ENG-PRC-014 §4.1–§4.3",
        "Not waiver-eligible: the SWBD-PV breakers are protective devices not carried on CEL-2025-Q2 "
        "(ENG-PRC-014 §3 corollary 2), so an on-site witness test was required under §4.1. Test held "
        "07/08/2025 under switching order DO-2025-0677 with the SOC observing; record WT-0629-01 — all "
        "test points passed, disposition \u201cpass\u201d, signed by M. Halbrook, P.E. (witness engineer), "
        "S. Rennick (coordinator) and K. Osei (commissioning agent).",
        "Met",
    ),
    (
        "5. Installed equipment qualified",
        "ENG-PRC-014 §3, §4.1, §4.3; CEL-2025-Q2",
        "Five Vexlar VX-140C inverters, INV-C1 to INV-C5 (140 kW ac each; 700 kW ac in all) — CEL-2025-Q2, "
        "Inverters tab, row 18, UL 1741-SB, effective 09/16/2024. Certificate of conformance "
        "VX-CC-25-0522 (UL 1741 including Supplement SB; IEEE 1547-2018 Category III) on file, together "
        "with the firmware family (4.2) recorded at the witness test.",
        "Met",
    ),
    (
        "6. AHJ final approval",
        "ISA Art. 6.2; City of Wrenford permit WEP-25-0317",
        "Certificate of Final Approval 07/02/2025, final inspection \u201cApproved; no corrections\u201d, "
        "for the 700 kW ac system including the PV switchboard, the 750 kVA step-up transformer and its "
        "13.2 kV interconnection. The permit allows energization and parallel operation on the utility's "
        "permission.",
        "Met",
    ),
    (
        "7. Customer-side provisions for the Company's facilities",
        "ISA Art. 5.2; TCS-02 §3.4",
        "Dedicated 20 A branch circuit (panel PP-1, Circuit 1) to the utility RTU enclosure on the POI "
        "pole, through a 1.5 kVA online UPS stated at 5.5 h at the RTU load. On the Corvane OL-1500R data "
        "sheet (OL1500R-DS Rev 4) that is consistent with a 25 W RTU load and, derated 20 % for end of "
        "battery life as the sheet requires, gives 4.4 h — above the four hours TCS-02 §3.4 requires.",
        "Met",
    ),
]

tbl = doc.add_table(rows=1 + len(rows), cols=4)
tbl.style = "Table Grid"
tbl.autofit = False
tbl.allow_autofit = False
tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
col_w = [Inches(1.20), Inches(1.14), Inches(3.16), Inches(1.20)]
headers = ["Condition", "Governing provision", "Record (as it stands at 07/14/2025)", "Status"]
for j, h in enumerate(headers):
    cell = tbl.rows[0].cells[j]
    cell.text = ""
    pp = cell.paragraphs[0]
    pp.paragraph_format.space_after = Pt(2)
    pp.paragraph_format.space_before = Pt(2)
    add_run(pp, h, bold=True, size=Pt(8), color=RGBColor(0xFF, 0xFF, 0xFF))
    set_cell_bg(cell, "1F3864")

for i, r in enumerate(rows, start=1):
    for j, val in enumerate(r):
        cell = tbl.rows[i].cells[j]
        cell.text = ""
        pp = cell.paragraphs[0]
        pp.paragraph_format.space_after = Pt(2)
        pp.paragraph_format.space_before = Pt(2)
        add_run(pp, val, bold=(j == 0), size=Pt(8))
        if i % 2 == 0:
            set_cell_bg(cell, "F2F5F9")

set_col_widths(tbl, col_w)
for i, row in enumerate(tbl.rows):
    trPr = row._tr.get_or_add_trPr()
    cantSplit = OxmlElement("w:cantSplit")
    trPr.append(cantSplit)
    if i == 0:
        th = OxmlElement("w:tblHeader")
        trPr.append(th)
    for j, cell in enumerate(row.cells):
        cell.width = col_w[j]

doc.add_paragraph().paragraph_format.space_after = Pt(2)

# ================================================================ 3
heading(doc, "3.", "What remains outstanding — what it is, what it rests on, who does it, and whether it can be done before 08/04/2025")

subheading(doc, "3.1", "The SOC's live-telemetry confirmation, given at the moment of issuance")

p = body(doc, space_after=4)
add_run(p, "What it is. ", bold=True)
add_run(
    p,
    "A confirmation by the SOC Shift Supervisor, on shift at the time PTO is issued, that the "
    "utility-owned RTU at the point of interconnection is (a) physically installed, configured and "
    "end-to-end commissioned; (b) communicating with Alleniom SCADA over an approved transport at the "
    "refresh cadence of TCS-02 §6; and (c) presenting every data point required by TCS-02 §6 as valid — "
    "not stale, not forced, not flagged bad-quality — at the SCADA operator display at that moment.",
)

p = body(doc, space_after=4)
add_run(p, "What it rests on. ", bold=True)
add_run(
    p,
    "TCS-02 §5, which provides that \u201ccompliance with §5 is confirmed by the SOC Shift Supervisor on "
    "shift at the time PTO is requested,\u201d and §5(c), which fixes the test at \u201cthe moment Permission "
    "to Operate (PTO) is issued\u201d; ISA Art. 7.2 (\u201clive telemetry at the System Operations Center is "
    "a condition of permission to operate\u201d); and your own SOC PTO-Hold Log, Notes 2 and 3 (\u201cSOC "
    "confirms live telemetry at the moment PTO is requested\u201d).",
)

p = body(doc, space_after=4)
add_run(p, "Why it is still open. ", bold=True)
add_run(
    p,
    "The confirmation recorded on the commissioning checklist and against the interconnection file is "
    "dated 07/08/2025 — two days before the PTO request of 07/10/2025 and 27 days before the requested "
    "operating date. It is a point-in-time confirmation and cannot be carried forward. Nothing adverse "
    "underlies it: the RTU was accepted on 07/08/2025 and the site is not on the SOC PTO-Hold Log. But "
    "the record as it stands at 07/14/2025 contains no §5 confirmation given at the time of issuance.",
)

p = body(doc, space_after=4)
add_run(p, "What has to be done, and by whom. ", bold=True)
add_run(
    p,
    "You, as SOC Shift Supervisor, give the confirmation on 08/04/2025 at the moment of issuance and "
    "record it against the interconnection file with operator initials and timestamp (SOC PTO-Hold Log, "
    "Note 5). No action falls to the DER Program Office, to SCADA/EMS Engineering, to Distribution "
    "Protection Engineering or to Corwyn Realty Partners to enable it.",
)

p = body(doc, space_after=4)
add_run(p, "Can it be done before 08/04/2025? ", bold=True)
add_run(
    p,
    "Yes. It is a single confirmation by you, available on the day itself; it requires no field work, no "
    "third party and no equipment. Fifteen business days remain between the date of this memorandum and "
    "the requested operating date, and nothing has to be scheduled in them.",
)

p = body(doc, space_after=8)
add_run(p, "If it is not satisfied at that moment. ", bold=True)
add_run(
    p,
    "TCS-02 §5 states no interim, provisional, partial or conditional provision, and PTO is not to be "
    "issued until §5 is satisfied. If the points are not valid at the displayed moment, hold the PTO and "
    "log the site on the SOC PTO-Hold Log under TCS-02 §5, as the seven sites already on that log are "
    "held. The confirmation and issuance follow when the condition is met, on 08/04/2025 or later.",
)

subheading(doc, "3.2", "Recorded for completeness — not a bar: the pending CEL edition")

body(
    doc,
    "CEL-2025-Q2 carries a next scheduled edition, CEL-2025-Q3, planned for 07/31/2025, four days before "
    "the requested operating date. ENG-PRC-014 §3 keys waiver eligibility to the CEL edition in force on "
    "the waiver date, so a republication can turn a waiver-eligible site. This site does not rest on a "
    "waiver: the witness test that ENG-PRC-014 §4.1 required has been performed and dispositioned "
    "(07/08/2025), and the qualification route on the file is the signed witness-test disposition under "
    "§4.3. A Q3 republication therefore does not reopen the qualification question for PXA-2023-0629. No "
    "action is required. On the record as it stands at 07/14/2025 the VX-140C is listed at Inverters tab "
    "row 18, and if Standards Engineering (E. Solberg), as CEL owner, advises the Office before 08/04/2025 "
    "that the model has been removed from the current edition, that advice will be passed to you before "
    "issuance.",
    space_after=8,
)

# ================================================================ 4
heading(doc, "4.", "What the Office examined and found not to stand in the way")

bullet(
    doc,
    "The Weekly Active Queue Export of 07/14/2025 carries PXA-2023-0629 in active processing "
    "(status \u201ccommissioning\u201d, 700 kW, ALN-072, queue date 07/11/2023). It appears in none of the "
    "On-Hold Queue Export of 07/14/2025 (140 rows, none for this site), the Abnormality Hold List "
    "(T. Ibarra, 07/14/2025) or the Standards Conflict Hold List (SCR-HL-004 Rev 12). There is no hold "
    "against the application to be cleared and no notice to be answered.",
    lead="No queue hold or notice. ",
)
bullet(
    doc,
    "The Construction Work-Order Payment Ledger as of 07/14/2025 (S. Petrakis, Finance) records no "
    "invoice against PXA-2023-0629 — no open balance, and therefore no payment-default hold under Tariff "
    "§12.5. The five open-balance rows on that ledger belong to other projects.",
    lead="No unpaid construction work order. ",
)
bullet(
    doc,
    "The site is not on the Completed Sites Awaiting Utility Equipment register (DER-EQP-COMPL Rev 3, "
    "07/14/2025). The RTU and the POI recloser are installed at the site, so the ~8-month supplier lead "
    "time, the 08/2025 and 03/2026 delivery slots and any OG-17 deployment ranking do not touch this "
    "application.",
    lead="No equipment outstanding. ",
)
bullet(
    doc,
    "As-built nameplate is 700 kW ac (five 140 kW inverters), matching the material term in ISA "
    "Art. 2.4 and 2.6 and the permit. The facility is an in-scope commercial small-scale facility "
    "(500 kW – 1 MW; DIS-01 Table 3-1; Tariff §12.2(a)) on its own nameplate. The Existing-DER Register "
    "Extract of 07/14/2025 shows no other DER of 500 kW or more at 2400 Corwyn Parkway, so no aggregation "
    "recognition under DIS-01 §3.4 or §3.6 is claimed or needed; and no change to the "
    "executed capacity or POI is proposed, so DIS-01 §7 and Tariff §12.6 are not engaged.",
    lead="Capacity, classification and aggregation. ",
)
bullet(
    doc,
    "The conflict between DIS-01 Table 5-1 (Category 2 — POI recloser not required) and DPS-07 §4.2 "
    "(POI recloser required, no exceptions) that parks twelve applications at initial screening "
    "(SCR-HL-004; ERP-9 §3 referral path) does not reach this site. A utility-owned POI recloser is "
    "installed here and its DPS-07 §6.2 site acceptance items have been accepted in writing. The "
    "reconciliation of that conflict is not a condition of this site's PTO.",
    lead="The POI recloser standards conflict. ",
)
bullet(
    doc,
    "The PV monitoring cabinet DAS-1 (Vexlar VX-Link gateway and cellular modem, fed from office "
    "building panel LP-2) is the Interconnection Customer's own monitoring and is expressly not part of "
    "the Company's telemetry (ISA Exhibit B.3). It is therefore not offered or relied on as the TCS-02 "
    "§4.1 approved transport; the transport question belongs to the RTU's own configuration, which is "
    "under separate review (§6).",
    lead="Customer monitoring is not the telemetry path. ",
)
bullet(
    doc,
    "The only parallel operation recorded at the site is the witness-test window of 07/08/2025, "
    "08:10 to 15:35, under Distribution Operations switching order DO-2025-0677 with the SOC observing "
    "(WT-0629-01), which ISA Art. 6.1 permits; the POI recloser is otherwise kept open until PTO. There "
    "is no unauthorized energization or parallel operation on the record that would have to be cured or "
    "addressed before issuance.",
    lead="No parallel operation outside the witness test. ",
)
bullet(
    doc,
    "ENG-PRC-014 §4.3 requires a single commissioning record comprising the completed checklist "
    "(including the CEL edition and row reference for each listed model), the signed witness-test "
    "disposition, and the manufacturer's certificate of conformance. All three are on the file, and the "
    "commissioning record is therefore present as §4.3 requires before the SOC issues PTO.",
    lead="The commissioning record is complete on its face. ",
)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)

# ================================================================ 5
heading(doc, "5.", "Corwyn Realty Partners — nothing to settle before PTO")

body(
    doc,
    "On the record as it stands at 07/14/2025 no outstanding action falls to the Interconnection "
    "Customer, or to its contractor Brantley Electric Company, before PTO:",
)
bullet(
    doc,
    "Final approval under City of Wrenford permit WEP-25-0317 issued 07/02/2025, \u201cApproved; no "
    "corrections\u201d. The permit's own condition is satisfied.",
    lead="AHJ approval obtained. ",
)
bullet(doc, "No invoice and no open balance on the construction work-order ledger.", lead="Construction work order settled. ")
bullet(
    doc,
    "Auxiliary panel PP-1, the RTU enclosure, station service and the UPS are installed, inspected "
    "under permit WEP-25-0317 (equipment set 06/23/2025; final 07/02/2025 \u201cApproved; no "
    "corrections\u201d) and documented on drawing E-101 Rev C.",
    lead="Site provisions for the Company's facilities complete. ",
)
bullet(
    doc,
    "No item on the commissioning checklist of 07/14/2025 is recorded as outstanding against the "
    "customer or its commissioning agent.",
    lead="Nothing outstanding on the checklist. ",
)

body(doc, space_after=6)
p = body(doc, space_after=8)
add_run(p, "Two points for the PTO letter — obligations after PTO, not conditions of issuance. ", bold=True)
add_run(
    p,
    "First, the first parallel operation after PTO is observed by the System Operations Center with the "
    "POI recloser under SCADA supervision (ISA Art. 6.3; DPS-07 §6.3); the date and time should be "
    "coordinated with the customer's operating representative, the Corwyn Office Complex property "
    "management office, at (612) 555-0827 (ISA Art. 8.1). Second, the customer may make no change to the "
    "Facility's equipment or settings without the Company's written consent (ISA Art. 8.7) and operates "
    "at the IEEE 1547-2018 Category III default settings and constant power factor 1.00 unless the "
    "Company directs otherwise in writing (ISA Exhibit B.1); the witness test restored and verified those "
    "settings after the trip thresholds used for the tests (WT-0629-01, Sheets 1 to 5, item 10).",
)

# ================================================================ 6
heading(doc, "6.", "Matters under separate review — not decided here, and not treated as bars")

body(
    doc,
    "Four matters are under separate review by other groups. They are not the subject of this "
    "memorandum. This determination does not decide them and does not treat them as bars:",
)
bullet(doc, "SCADA/EMS Engineering and Distribution Protection Engineering.", lead="The installation, configuration and commissioning tests of the Company's RTU and POI recloser at the site — ")
bullet(doc, "Distribution Protection Engineering (N. Achterberg, P.E.), which issued them and keeps them outside these records.", lead="The POI recloser's settings and the protection coordination study behind them — ")
bullet(doc, "Meera Vellanki, Manager, Interconnection Studies, under the weekly queue reports.", lead="The site's queue position — ")
bullet(doc, "Ivo Grantham's DER Planning Group, which keeps them outside these records.", lead="The system impact study and its conditions — ")

body(doc, space_after=6)
body(
    doc,
    "The Office's answer is given on the record before it. If any of those groups issues a written "
    "adverse determination, or withdraws an acceptance that the ISA makes precedent to PTO — for example "
    "the RTU acceptance of 07/08/2025 or the written site acceptance of 07/08/2025 — the condition in ISA "
    "Art. 6.2 would no longer be met on its face, and the SOC should hold the PTO until it is restored. "
    "Nothing of that kind is on the record at 07/14/2025.",
    space_after=8,
)

# ================================================================ 7
heading(doc, "7.", "Determination")

det = [
    ("1.", "Permission to Operate for Corwyn Office Complex PV (PXA-2023-0629) is not barred by anything on the record as it stands at 07/14/2025. It may issue for 08/04/2025."),
    ("2.", "Issuance is subject to the SOC's live-telemetry confirmation under TCS-02 §5, given at the moment of issuance and recorded against the interconnection file (§3.1). Nothing else is outstanding."),
    ("3.", "No action is required of Corwyn Realty Partners before PTO (§5)."),
    ("4.", "If the §5 confirmation is not satisfied at that moment, hold the PTO and log the site on the SOC PTO-Hold Log under TCS-02 §5."),
    ("5.", "This memorandum is the DER Program Office's answer to your inquiry and closes the Office's PTO review for this site. The determination is recorded in the DER Program Backlog Review project as the site's work package."),
]
for num, txt in det:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.35)
    p.paragraph_format.first_line_indent = Inches(-0.35)
    p.paragraph_format.space_after = Pt(4)
    add_run(p, num + "\t", bold=True)
    add_run(p, txt)

# ================================================================ 8
heading(doc, "8.", "Signature")

body(doc, "Reviewed and recommended for issue:", space_after=18)
sig = doc.add_table(rows=3, cols=2)
no_borders(sig)
sig_data = [
    ("________________________________________", "____________________"),
    ("Reviewing Engineer, P.E.", "Date"),
    ("DER Program Office, Alleniom Utilities", "P.E. licence no. ____________________"),
]
for i, (a, b) in enumerate(sig_data):
    c0, c1 = sig.rows[i].cells
    c0.width = Inches(3.9)
    c1.width = Inches(2.8)
    for cell, txt, small in ((c0, a, i > 0), (c1, b, i > 0)):
        cell.text = ""
        pp = cell.paragraphs[0]
        pp.paragraph_format.space_after = Pt(2)
        pp.paragraph_format.space_before = Pt(2)
        add_run(pp, txt, size=Pt(9) if small else Pt(10.5), bold=(i == 1), color=GREY if small else None)

# ================================================================ Attachment A
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(8)
p.paragraph_format.space_after = Pt(4)
p.paragraph_format.keep_with_next = True
add_run(p, "ATTACHMENT A", bold=True, size=Pt(10.5), color=NAVY)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(4)
add_run(p, "Record relied on — interconnection file PXA-2023-0629 at 07/14/2025", bold=True, size=Pt(9.5))

att = [
    ("Agreement", "ISA-Corwyn-Office-Complex, executed agreement, 09/12/2024, and Executed Summary (Rev Final)."),
    ("Commissioning", "DER Commissioning Checklist CX-CW-01 Rev 2, 07/14/2025 (S. Rennick); DER Witness Test Record WT-0629-01 Rev 0, 07/08/2025 (M. Halbrook, P.E.); Vexlar Certificate of Conformance VX-CC-25-0522, 05/22/2025."),
    ("Permit", "City of Wrenford Electrical Permit WEP-25-0317, issued 05/27/2025; Certificate of Final Approval, 07/02/2025."),
    ("Customer correspondence", "Corwyn Realty Partners request for permission to operate, 07/10/2025 (N. Ferreira-Holt)."),
    ("Design record", "Equipment Schedule E-101 Rev C; Canopy Cable Schedule E-201 Rev C; Canopy String and Combiner Schedule E-301 Rev C; Monitoring and Communications Schedule E-401 Rev C — Brantley Electric Company, 06/24/2025."),
    ("Standards", "DIS-01 Rev 4; DPS-07 Rev 2; TCS-02 Rev 1; ENG-PRC-014 Rev 3; CEL-2025-Q2; ERP-9 Rev 2 with Form ER-11 and Bulletin EB-2025-03; APUC-filed Interconnection Tariff §12 (Vol. III, Sheet 214)."),
    ("Registers as of 07/14/2025", "Weekly Active Queue Export; Weekly On-Hold Queue Export; SOC PTO-Hold Log DER-EQP-SOC-PTOH; Completed Sites Awaiting Utility Equipment DER-EQP-COMPL Rev 3; Construction Work-Order Payment Ledger; Withdrawal Notice Log ICQ-WNL-STANDING; Existing-DER Register Extract (ICS-REG-EXT); Abnormality Hold List; Standards Conflict Hold List SCR-HL-004 Rev 12; SIS Backlog Status DPG-SIS-BL-2025-07."),
    ("Vendor data", "Corvane OL-1500R Online Double-Conversion UPS Data Sheet, OL1500R-DS Rev 4."),
]
for lead, txt in att:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.first_line_indent = Inches(-0.25)
    p.paragraph_format.space_after = Pt(2)
    add_run(p, lead + " — ", bold=True, size=Pt(8))
    add_run(p, txt, size=Pt(8))

# ---- footer
footer = doc.sections[0].footer
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_run(
    fp,
    "Alleniom Utilities · DER Program Office · DER-PO-2025-0629-PTO-01 Rev 1 · Corwyn Office Complex PV (PXA-2023-0629) · Page ",
    size=Pt(8),
    color=GREY,
)
add_page_field(fp, "PAGE")
add_run(fp, " of ", size=Pt(8), color=GREY)
add_page_field(fp, "NUMPAGES")

out = "/filesystem/Corwyn_PTO_Memo.docx"
doc.save(out)
print("saved", out)
