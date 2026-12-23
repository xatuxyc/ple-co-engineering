#!/usr/bin/env python3
"""Build the DER Program Office written response for the Feeder ALN-108
pre-application request (Northline Renewables LLC, dated 07/02/2025)."""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = "/filesystem/ALN-108_PreApplication_Response.docx"

NAVY = RGBColor(0x1F, 0x3B, 0x57)
DARK = RGBColor(0x22, 0x22, 0x22)
GREY = RGBColor(0x55, 0x55, 0x55)

doc = Document()

# ---------------------------------------------------------------- page setup
for s in doc.sections:
    s.top_margin = Inches(0.7)
    s.bottom_margin = Inches(0.7)
    s.left_margin = Inches(0.8)
    s.right_margin = Inches(0.8)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(10.5)
normal.font.color.rgb = DARK
normal.paragraph_format.space_after = Pt(5)
normal.paragraph_format.space_before = Pt(0)
normal.paragraph_format.line_spacing = 1.05
rpr = normal.element.get_or_add_rPr()
rf = rpr.find(qn("w:rFonts"))
if rf is None:
    rf = OxmlElement("w:rFonts")
    rpr.append(rf)
rf.set(qn("w:eastAsia"), "Calibri")

for name, size, color, before, after in (
    ("Heading 1", 13.0, NAVY, 12, 4),
    ("Heading 2", 11.0, NAVY, 10, 3),
    ("Heading 3", 10.5, NAVY, 8, 2),
):
    st = styles[name]
    st.font.name = "Calibri"
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = color
    st.font.italic = False
    st.paragraph_format.space_before = Pt(before)
    st.paragraph_format.space_after = Pt(after)
    st.paragraph_format.keep_with_next = True


# ---------------------------------------------------------------- helpers
def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def cell_text(cell, text, bold=False, size=9.5, color=None, italic=False,
              align=None):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.line_spacing = 1.0
    if align is not None:
        p.alignment = align
    parts = str(text).split("\n")
    for i, part in enumerate(parts):
        if i:
            p = cell.add_paragraph()
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            if align is not None:
                p.alignment = align
        r = p.add_run(part)
        r.bold = bold
        r.italic = italic
        r.font.size = Pt(size)
        r.font.name = "Calibri"
        if color is not None:
            r.font.color.rgb = color
    return cell


def make_table(headers, rows, widths, header_fill="1F3B57",
               zebra="EEF2F7", font=9.5, first_col_bold=False,
               header_color=RGBColor(0xFF, 0xFF, 0xFF)):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        shade(hdr[i], header_fill)
        cell_text(hdr[i], h, bold=True, size=font, color=header_color)
    for j, row in enumerate(rows):
        cells = t.add_row().cells
        for i, val in enumerate(row):
            bold = first_col_bold and i == 0
            cell_text(cells[i], val, bold=bold, size=font)
            if zebra and j % 2 == 1:
                shade(cells[i], zebra)
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
        trPr_r = row._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit")
        cs.set(qn("w:val"), "true")
        trPr_r.append(cs)
    # repeat header row
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def para(text="", bold=False, italic=False, size=10.5, align=None,
         color=None, before=None, after=None, indent=None, style=None):
    p = doc.add_paragraph(style=style)
    if align is not None:
        p.alignment = align
    if before is not None:
        p.paragraph_format.space_before = Pt(before)
    if after is not None:
        p.paragraph_format.space_after = Pt(after)
    if indent is not None:
        p.paragraph_format.left_indent = Inches(indent)
    if text:
        r = p.add_run(text)
        r.bold = bold
        r.italic = italic
        r.font.size = Pt(size)
        if color is not None:
            r.font.color.rgb = color
    return p


def rich(segments, align=None, before=None, after=None, indent=None,
         size=10.5, style=None):
    """segments: list of (text, bold, italic)."""
    p = doc.add_paragraph(style=style)
    if align is not None:
        p.alignment = align
    if before is not None:
        p.paragraph_format.space_before = Pt(before)
    if after is not None:
        p.paragraph_format.space_after = Pt(after)
    if indent is not None:
        p.paragraph_format.left_indent = Inches(indent)
    for text, b, i in segments:
        r = p.add_run(text)
        r.bold = b
        r.italic = i
        r.font.size = Pt(size)
    return p


def dash_bullet(text_segments, indent=0.22):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(indent)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run("\u2013\u2003")
    r.font.size = Pt(10.5)
    for text, b, i in text_segments:
        r = p.add_run(text)
        r.bold = b
        r.italic = i
        r.font.size = Pt(10.5)
    return p


def rule(color="1F3B57", size=12):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(6)
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color)
    bdr.append(bottom)
    pPr.append(bdr)
    return p


# ---------------------------------------------------------------- letterhead
p = para("ALLENIOM UTILITIES", bold=True, size=16, color=NAVY, after=0)
p = para("DER Program Office", bold=True, size=11.5, color=NAVY, after=0)
para("4200 Veldmere Boulevard, Halston, Alleron 01HA  \u00b7  (612) 555-0100  "
     "\u00b7  der.program@alleniom.com  \u00b7  alleniom.com",
     size=8.5, color=GREY, after=0)
rule()

para("PRE-APPLICATION RESPONSE \u2014 FEEDER AVAILABLE CAPACITY",
     bold=True, size=12.5, color=NAVY, after=6)

make_table(
    ["Field", "Entry"],
    [
        ["Our reference",
         "DER-PO-ALN-108-2025-01 (pre-application response, Feeder ALN-108)"],
        ["Your reference",
         "Northline Renewables LLC Pre-Application Request \u2014 3 MW project on "
         "Feeder ALN-108, dated 07/02/2025 (signed P. Ashford)"],
        ["Date of response", "07/14/2025"],
        ["Addressee",
         "Peter Ashford, Director of Project Development, Northline Renewables LLC,\n"
         "1840 Ferngate Parkway, Suite 210, Halston, Alleron 02HA  \u00b7  "
         "peter.ashford@northlinerenewables.com"],
        ["Issued by",
         "DER Program Office, Alleniom Utilities (der.program@alleniom.com)"],
        ["Prepared with",
         "Distribution Planning (June Halloway, Distribution Planning Engineer) \u2014 "
         "owner of the Feeder Hosting Capacity Map and of the Feeder ALN-108 "
         "planning study of record"],
        ["Internal copy",
         "Meera Vellanki, Manager \u2014 Interconnection Studies; Ivo Grantham, "
         "Manager \u2014 DER Planning Group"],
        ["Subject",
         "Written confirmation of available capacity on Feeder ALN-108 for a 3 MW "
         "pure-generation (export-only) project \u2014 working name \u201cElderpine "
         "Solar I\u201d, Elderpine substation service area, 13.2 kV"],
        ["Governing records",
         "Feeder Hosting Capacity Map HCM-2024-Q2 (published 05/15/2024); Feeder "
         "ALN-108 Planning Study PLN-ALN-108-2024-10 (10/15/2024); Active Queue "
         "Report as of 07/14/2025; On-Hold Queue Report as of 07/14/2025; Withdrawal "
         "Notice Log (Rev 2025.28, as of 07/14/2025); APUC-filed Tariff \u00a712; "
         "DIS-01 Rev 4; TCS-02; DPS-07 Rev 2"],
    ],
    widths=[1.35, 5.55],
    font=9.0,
    first_col_bold=True,
)

# ---------------------------------------------------------------- 1. the call
doc.add_heading("1.  Determination \u2014 the call made on this request", level=1)

rich([("The DER Program Office does not confirm that the 3.0 MW shown on the "
       "published Feeder Hosting Capacity Map remains available on Feeder ALN-108. ",
       True, False),
      ("Adjusted to the interconnection queue activity of record as of 07/14/2025, "
       "the available capacity on Feeder ALN-108 is 0.8 MW. A 3 MW pure-generation "
       "project at the requested nameplate exceeds the available capacity on the "
       "feeder by 2.2 MW and cannot be confirmed as accommodated on Feeder ALN-108 "
       "at 3 MW.", False, False)])

make_table(
    ["#", "Determination", "Basis relied on"],
    [
        ["D-1",
         "The published available capacity of record for Feeder ALN-108 is 3.0 MW "
         "(Elderpine substation, 13.2 kV, pure-generation category, last completed "
         "planning study 04/2024). That value remains the value of record on the "
         "map until the map is republished; it is not, however, a statement of "
         "capacity available today.",
         "HCM-2024-Q2, Title Block (published 05/15/2024) and Feeder Capacity tab, "
         "row ALN-108; map Applicability note: published values do not reflect "
         "interconnection queue activity recorded after the publication date, and "
         "\u201ca pre-application capacity response is prepared against the published "
         "value as adjusted for queue entries added since publication.\u201d"],
        ["D-2",
         "Two interconnection applications on Feeder ALN-108 have been queued since "
         "the 05/15/2024 publication and are netted against the published value: "
         "PXA-2024-0231, 1.2 MW, queued 09/18/2024 (now in system impact study) and "
         "PXA-2025-0044, 1.0 MW, queued 02/06/2025 (now in technical screening). "
         "Total post-publication queue demand: 2.2 MW.",
         "Active Queue Report as of 07/14/2025, rows for Feeder ALN-108; "
         "PLN-ALN-108-2024-10 \u00a73 (which identified the 1.2 MW entry as the sole "
         "post-publication queue addition to its date)."],
        ["D-3",
         "The interim netted figure of 1.8 MW recorded in the Feeder ALN-108 "
         "Planning Study of 10/15/2024 is no longer the current position. It netted "
         "the 1.2 MW entry only. The 1.0 MW application queued 02/06/2025 post-dates "
         "that study and, on the study\u2019s own stated limitation, requires the "
         "interim position to be reassessed. Reassessment on the same straight-line "
         "nameplate basis gives 3.0 \u2212 1.2 \u2212 1.0 = 0.8 MW.",
         "PLN-ALN-108-2024-10 \u00a74 (interim netted figure) and \u00a74, first "
         "limitation (figure reflects the queue as of 10/15/2024 only; later queue "
         "additions require reassessment); Active Queue Report as of 07/14/2025."],
        ["D-4",
         "Available capacity on Feeder ALN-108 for a pure-generation interconnection, "
         "as of 07/14/2025: 0.8 MW (working interim figure, straight-line nameplate "
         "netting; not a study result and not a reservation of capacity).",
         "Derivation at Section 2 below; HCM-2024-Q2 Applicability note; "
         "PLN-ALN-108-2024-10 \u00a75, recommendation 1 (interim figures to be used "
         "in pre-application dialogue between the study date and the next map "
         "refresh)."],
        ["D-5",
         "The request for written confirmation of 3.0 MW available capacity is "
         "declined for the reasons given. The project as scoped (3 MW-AC, 100% "
         "export, front-of-the-meter) is not confirmed as accommodated on Feeder "
         "ALN-108. Reducing nameplate to not more than 0.8 MW, or an alternative "
         "feeder or substation area, are the paths available to the requester.",
         "Determinations D-1 to D-4; APUC-filed Tariff \u00a712.3 (queue position "
         "established on a complete application, not on a pre-application inquiry)."],
        ["D-6",
         "No feeder-specific conditions, restrictions, or upgrade indications are "
         "identified for Feeder ALN-108 at this time. Distribution Planning has not "
         "completed a full feeder-level re-study of ALN-108; the requirements and "
         "schedule factors that will attach to a project of this size are set out at "
         "Section 4.",
         "PLN-ALN-108-2024-10 \u00a71 and \u00a74 (interim update only; a full "
         "feeder re-study is required and may yield a different value); DIS-01 Rev 4 "
         "Table 3-1 and Table 5-1; TCS-02 \u00a75; DPS-07 Rev 2 \u00a74.2; "
         "SCADA-EQP-2025-06 (06/30/2025)."],
        ["D-7",
         "A pre-application dialogue meeting with Distribution Planning and the DER "
         "Program Office is offered, as requested. The Program Office will convene it "
         "within ten (10) business days of the requester\u2019s confirmation of "
         "availability.",
         "Requester\u2019s requested response item 3; PLN-ALN-108-2024-10 \u00a75, "
         "recommendation 4 (pre-application inquirers on ALN-108 are to be directed "
         "to Distribution Planning for confirmation)."],
        ["D-8",
         "The request is flagged for map maintenance. A priority feeder-level "
         "re-study and refresh of Feeder ALN-108 is being requested from Distribution "
         "Planning, and the 10/15/2024 interim study is to be reissued or superseded, "
         "so that the published and working figures agree. This case is recorded and "
         "closed in the Program Office case tracking with that follow-up logged.",
         "HCM-2024-Q2 Refresh commitment and Refresh prioritization criteria; "
         "PLN-ALN-108-2024-10 \u00a75, recommendation 3 (document to be reissued or "
         "superseded if further queue activity arises); Regulatory Affairs tasking "
         "memo RA-2025-07-01 \u00a73.7."],
    ],
    widths=[0.38, 3.05, 3.47],
    font=8.8,
)

# ---------------------------------------------------------------- 2 derivation
doc.add_heading("2.  How the figure was derived", level=1)

para("The figure this response carries is the published available capacity for "
     "Feeder ALN-108 as adjusted for the interconnection queue entries recorded on "
     "the feeder since the publication date, which is the treatment the map itself "
     "prescribes for a pre-application capacity response.")

make_table(
    ["Step", "Item", "MW", "Source of record"],
    [
        ["A",
         "Published available capacity, Feeder ALN-108, Elderpine substation, "
         "13.2 kV, pure-generation category (last completed planning study 04/2024)",
         "3.0",
         "HCM-2024-Q2, published 05/15/2024 \u2014 Feeder Capacity tab, row ALN-108"],
        ["B",
         "Less PXA-2024-0231 \u2014 1.2 MW pure-generation application, queued "
         "09/18/2024, status system impact study",
         "\u2212 1.2",
         "Active Queue Report as of 07/14/2025; identified as the post-publication "
         "queue addition in PLN-ALN-108-2024-10 \u00a73"],
        ["C",
         "Interim netted available capacity stated in the Feeder ALN-108 Planning "
         "Study of 10/15/2024 (3.0 \u2212 1.2)",
         "1.8",
         "PLN-ALN-108-2024-10 \u00a74 \u2014 correct as of its date; superseded for "
         "current use"],
        ["D",
         "Less PXA-2025-0044 \u2014 1.0 MW pure-generation application, queued "
         "02/06/2025, status technical screening (post-dates the 10/15/2024 study)",
         "\u2212 1.0",
         "Active Queue Report as of 07/14/2025"],
        ["E",
         "AVAILABLE CAPACITY ON FEEDER ALN-108 AS OF 07/14/2025",
         "0.8",
         "This response"],
        ["F",
         "Requested project nameplate (3.0 MW-AC, 100% export, front-of-the-meter) "
         "against the available capacity \u2014 shortfall",
         "2.2",
         "Requester\u2019s pre-application request dated 07/02/2025"],
    ],
    widths=[0.45, 2.85, 0.62, 2.98],
    font=8.8,
)
para("Rounding: values are carried at one decimal place in MW as they appear on the "
     "records cited; no rounding difference arises in the derivation.",
     size=9, italic=True, color=GREY, after=8)

# ---------------------------------------------------------------- 3 records
doc.add_heading("3.  Records checked, and why they do not change the figure", level=1)

para("In preparing this response the Program Office reviewed the current Program "
     "records for Feeder ALN-108 as they stand at 07/14/2025 and tested the figure "
     "against each of them.")

dash_bullet([("Queue entries that pre-date the publication. ", True, False),
             ("Two additional applications are recorded on Feeder ALN-108: "
              "PXA-2023-0894 (1.1 MW, queued 11/20/2023, ISA executed) and "
              "PXA-2024-0091 (690 kW, queued 04/03/2024, construction). Both were "
              "queued before the 05/15/2024 publication and are therefore already "
              "within the 3.0 MW published baseline; netting them again would "
              "double-count them. The 10/15/2024 study confirms that no other "
              "pending application, executed interconnection service agreement, or "
              "in-service DER addition on ALN-108 post-dates publication.", False, False)])
dash_bullet([("Total recorded queue demand on the feeder. ", True, False),
             ("All four recorded applications on Feeder ALN-108 total 3.99 MW of "
              "nameplate (1.1 + 0.69 + 1.2 + 1.0 MW). Only the 2.2 MW queued after "
              "publication is netted against the 3.0 MW published value; the 1.79 MW "
              "queued before publication sits inside that value.", False, False)])
dash_bullet([("On-hold queue. ", True, False),
             ("The On-Hold Queue Report as of 07/14/2025 lists 140 projects and "
              "carries none of the four Feeder ALN-108 applications (the export is "
              "keyed by project identifier and site and carries no feeder field, so "
              "it was tested by project identifier). No ALN-108 application is on "
              "hold, so no hold releases or reinstates capacity on this feeder.", False, False)])
dash_bullet([("Withdrawals and cancellations. ", True, False),
             ("The Withdrawal Notice Log (Rev 2025.28, as of 07/14/2025) records "
              "twelve notices of impending withdrawal or cancellation, none of them "
              "on any of the four Feeder ALN-108 applications (tested on project "
              "identifier). No ALN-108 application has been withdrawn, deemed "
              "withdrawn, or cancelled, so nothing is released back to the "
              "feeder\u2019s available capacity.", False, False)])
dash_bullet([("Screening holds. ", True, False),
             ("Neither the Abnormality Hold List nor the Standards Conflict Hold List "
              "(both as of 07/14/2025) carries a Feeder ALN-108 application. The "
              "capacities of the two netted entries therefore stand as filed, with no "
              "pending stated-versus-nameplate adjustment.", False, False)])
dash_bullet([("Existing-DER register. ", True, False),
             ("The Existing-DER Register Extract as of 07/14/2025 is compiled by "
              "service address and customer and carries no feeder assignment field, "
              "so it cannot be screened to Feeder ALN-108 directly; no entry "
              "identifies an Elderpine-area site, and the extract expressly excludes "
              "applications currently in queue, which are dealt with above. It "
              "therefore gives no basis to adjust the figure either way.", False, False)])
dash_bullet([("Study status. ", True, False),
             ("The DER Planning Group\u2019s System Impact Study Backlog Status "
              "report as of 07/14/2025 carries no System Impact Study row for Feeder "
              "ALN-108, so no completed or in-flight study result modifies the "
              "adjusted figure. The Program Office notes for the record that the "
              "Active Queue Report shows PXA-2024-0231 at system impact study stage "
              "while the SIS backlog carries no corresponding row; that is a records "
              "reconciliation point between Interconnection Studies and the DER "
              "Planning Group and does not alter the figure, because the netting is "
              "by queued capacity and not by study stage.", False, False)])

# ---------------------------------------------------------------- 4 requested items
doc.add_heading("4.  Responses to the three items requested", level=1)

doc.add_heading("Item 1 \u2014 written confirmation of currently available capacity "
                "for a 3 MW pure-generation interconnection", level=2)
para("Answered at Sections 1 and 2. The 3.0 MW published availability is not "
     "confirmed as current. The available capacity on Feeder ALN-108 as of "
     "07/14/2025 is 0.8 MW. A 3 MW project is 2.2 MW beyond it and cannot be "
     "confirmed as accommodated on the feeder.")

doc.add_heading("Item 2 \u2014 known conditions, restrictions, or upgrade indications "
                "for a 3 MW project at this location", level=2)
para("Distribution Planning has not identified any feeder-specific upgrade "
     "indication, condition, or restriction on Feeder ALN-108, because no full "
     "feeder-level re-study has been completed since the 04/2024 study of record. "
     "The 10/15/2024 update is an interim, straight-line netting only; it states "
     "expressly that a full feeder re-study may yield a different available "
     "capacity value depending on updated load recordings, revised existing-DER "
     "accounting, and the outcome of thermal, voltage, and protection screens. The "
     "following will nevertheless apply to a project of the size and configuration "
     "proposed, and the requester should carry them into its scoping:")
dash_bullet([("Classification and study path. ", True, False),
             ("At 3 MW-AC aggregate nameplate at the point of common coupling the "
              "project is medium-scale DER (1 MW \u2013 5 MW) under DIS-01 Rev 4 "
              "Table 3-1, in DER Program scope, and takes the review path of initial "
              "screening followed by a system impact study. No controlled operating "
              "limit below nameplate has been claimed; absent a valid UL 1741 / UL "
              "3141 power control system certification and an approved Control "
              "Narrative under DIS-01 \u00a73.6, nameplate governs for classification, "
              "program scope, and study.", False, False)])
dash_bullet([("Protective and control equipment. ", True, False),
             ("As a Category 3 export site the project will require a customer-owned "
              "lockable visible-break DER disconnect, a dedicated protection relay, a "
              "utility-owned point-of-interconnection recloser with an ANSI 32 "
              "directional-power element, and bidirectional revenue metering (DIS-01 "
              "Rev 4 Table 5-1; DPS-07 Rev 2).", False, False)])
dash_bullet([("Telemetry. ", True, False),
             ("A utility-owned RTU and live SCADA telemetry under TCS-02 are "
              "required at or above 500 kW and are a condition of Permission to "
              "Operate (TCS-02 \u00a75). The requester\u2019s stated plant-level "
              "SCADA-compatible controller is consistent with this, but the "
              "utility-owned RTU and its approved communications transport are "
              "provisioned by Alleniom.", False, False)])
dash_bullet([("Schedule and delivery. ", True, False),
             ("Utility-owned RTU and POI recloser supply is running at approximately "
              "eight months from purchase-order acknowledgement to delivery, with no "
              "expedite available from the approved suppliers (SCADA-EQP-2025-06 as "
              "of 06/30/2025). That interval, and the system impact study queue, are "
              "the material risks to the requester\u2019s Q4 2026 in-service target "
              "and should be built into project scheduling.", False, False)])
dash_bullet([("Feeder capacity. ", True, False),
             ("The binding constraint on this feeder is capacity, not equipment. Any "
              "3 MW request on Feeder ALN-108 would, on the current interim position, "
              "require feeder upgrades or mitigation to be identified in a full "
              "feeder-level study, at the requester\u2019s cost where attributable to "
              "the interconnection.", False, False)])

doc.add_heading("Item 3 \u2014 pre-application dialogue meeting", level=2)
para("The Program Office will convene a pre-application dialogue meeting with "
     "Distribution Planning at the requester\u2019s earliest convenience, and in any "
     "event within ten (10) business days of the requester confirming availability. "
     "Distribution Planning (June Halloway) and the DER Program Office will attend; "
     "Interconnection Studies and the DER Planning Group will be invited where study "
     "questions arise. The Program Office proposes the following agenda: (a) the "
     "adjusted capacity position on Feeder ALN-108 and the basis for it; (b) the "
     "scope and timing of the priority Feeder ALN-108 re-study; (c) project sizing "
     "options, including a nameplate of not more than 0.8 MW on Feeder ALN-108 or an "
     "alternative feeder in the Elderpine substation area (ALN-097 and ALN-103 are "
     "published in the same substation area, and would be confirmed on the same "
     "basis before any sizing decision is taken); (d) the protective, telemetry, and "
     "study requirements attaching to a medium-scale export project; and (e) the "
     "formal application requirements and indicative study timetable.")

# ---------------------------------------------------------------- 5 next steps
doc.add_heading("5.  What the Program Office recommends the requester do next", level=1)
dash_bullet([("Re-scope against 0.8 MW ", True, False),
             ("if Feeder ALN-108 is retained. A request at or below the adjusted "
              "available figure is the only nameplate this Office can indicate as "
              "compatible with the feeder\u2019s current headroom, and even then the "
              "position is subject to the full feeder re-study and to queue position "
              "on a complete application.", False, False)])
dash_bullet([("Alternatives in the Elderpine substation area. ", True, False),
             ("Published values for ALN-097 (6.1 MW) and ALN-103 (5.5 MW) appear on "
              "HCM-2024-Q2. Those values are subject to the same post-publication "
              "queue adjustment and the same confirmation process; the Program Office "
              "will provide current adjusted figures for any feeder the requester "
              "nominates.", False, False)])
dash_bullet([("Do not size or contract against the 3.0 MW published figure ", True, False),
             ("without written confirmation from Distribution Planning. The map front "
              "matter says the same thing: consult Distribution Planning before "
              "finalizing project sizing decisions on any feeder shown.", False, False)])
dash_bullet([("File when ready. ", True, False),
             ("Queue position is established on the date a complete application is "
              "determined complete (Tariff \u00a712.3). This response does not hold a "
              "queue position for the requester and does not reserve capacity.", False, False)])

# ---------------------------------------------------------------- 6 map maintenance
doc.add_heading("6.  Map maintenance arising from this request", level=1)
para("The Program Office has flagged Feeder ALN-108 for a priority re-study and map "
     "refresh by Distribution Planning under the map\u2019s published refresh "
     "prioritization criteria. Feeder ALN-108 qualifies on each limb of those "
     "criteria: the earliest pending pre-application date on the feeder "
     "(07/02/2025), a requested capacity (3.0 MW) that is large relative to the "
     "published available figure, and a pure-generation queue entry, which the "
     "criteria weight more heavily against feeder headroom than net-metering "
     "capacity at equivalent nameplate. The 10/15/2024 interim study is to be "
     "reissued or superseded so that the working figure and the published figure "
     "agree; the published 3.0 MW value is not altered on the map itself pending "
     "republication. The Program Office has also noted for Distribution Planning that "
     "the map\u2019s quarterly refresh commitment (last publication 05/15/2024) has "
     "not been met, which is the underlying reason a published value was able to "
     "drift 2.2 MW from the feeder\u2019s actual headroom.")

# ---------------------------------------------------------------- 7 status
doc.add_heading("7.  Status of this response", level=1)
para("This response is a pre-application capacity indication prepared by the DER "
     "Program Office against the published available capacity for Feeder ALN-108 as "
     "adjusted for interconnection queue activity recorded as of 07/14/2025. It is "
     "not a feeder-level planning study, an interconnection study, a determination "
     "on any application, or an offer of interconnection service; it establishes no "
     "queue position and reserves no capacity or headroom on Feeder ALN-108. Values "
     "will change with further queue activity, and any application will be studied "
     "on its own facts. Rights and obligations in respect of interconnection are "
     "established only by a complete application, the studies performed on it, and "
     "an executed Interconnection Service Agreement.")

para()
rich([("Questions on this response may be directed to the DER Program Office at "
       "der.program@alleniom.com or (612) 555-0100, and on feeder planning matters "
       "to June Halloway, Distribution Planning Engineer, "
       "june.halloway@alleniom.com.", False, False)])
para()
para("Yours faithfully,", after=26)
para("", after=0)
para("DER Program Office", bold=True, after=0)
para("Alleniom Utilities", after=0)
para("4200 Veldmere Boulevard, Halston, Alleron 01HA  \u00b7  (612) 555-0100  "
     "\u00b7  der.program@alleniom.com", size=9, color=GREY, after=8)
para("Issued by the DER Program Office on the records of Distribution Planning and "
     "Interconnection Studies current at 07/14/2025.",
     size=9, italic=True, color=GREY)

# ---------------------------------------------------------------- 8 documents relied on
doc.add_heading("8.  Documents and records relied on", level=1)
make_table(
    ["Record", "Date / version", "Use in this response"],
    [
        ["Northline Renewables LLC Pre-Application Request \u2014 3 MW project on "
         "Feeder ALN-108",
         "07/02/2025",
         "The request answered; requested capacity 3.0 MW-AC, pure generation, "
         "front-of-the-meter, export-only, ALN-108"],
        ["Feeder Hosting Capacity Map HCM-2024-Q2 (Feeder Capacity tab and Title "
         "Block), Distribution Planning",
         "Published 05/15/2024, Doc HCM-2024-Q2 Rev 1",
         "Baseline published available capacity 3.0 MW; Applicability note fixing "
         "the adjustment method for pre-application responses; refresh commitment "
         "and prioritization criteria"],
        ["Feeder ALN-108 Planning Study \u2014 Post-Publication Update Q3 2024, "
         "PLN-ALN-108-2024-10",
         "10/15/2024, Rev 1",
         "Interim netted figure 1.8 MW; statement of post-publication queue "
         "activity; stated limitations requiring reassessment for later queue "
         "additions"],
        ["Active Queue Report as of 07/14/2025 (ICQ export)",
         "07/14/2025",
         "The four queue entries on Feeder ALN-108; the two post-publication "
         "entries netted (PXA-2024-0231 1.2 MW, PXA-2025-0044 1.0 MW); the two "
         "pre-publication entries not netted"],
        ["On-Hold Queue Report as of 07/14/2025",
         "07/14/2025",
         "140 on-hold projects; none of the four ALN-108 applications is on hold"],
        ["Withdrawal Notice Log, ICQ-WNL-STANDING",
         "Rev 2025.28, as of 07/14/2025",
         "Twelve notices on record; none on an ALN-108 application; no capacity "
         "released"],
        ["Abnormality Hold List; Standards Conflict Hold List (SCR-HL-004 Rev 12)",
         "Both as of 07/14/2025",
         "No ALN-108 application held at screening; netted capacities stand as filed"],
        ["Existing-DER Register Extract (ICS-REG-EXT)",
         "As of 07/14/2025",
         "Checked for existing in-service DER on the feeder; extract carries no "
         "feeder field and excludes applications in queue"],
        ["System Impact Study Backlog Status, DPG-SIS-BL-2025-07",
         "07/14/2025, Rev 1",
         "No ALN-108 study row modifying the figure; records point noted at "
         "Section 3"],
        ["APUC-filed Electric Tariff Vol. III \u00a712 (Interconnection Provisions)",
         "Effective 03/01/2024",
         "\u00a712.2 program scope (medium-scale 1\u20135 MW); \u00a712.3 queue "
         "position established on a complete application"],
        ["DIS-01 Rev 4 DER Interconnection Standard; DPS-07 Rev 2; TCS-02",
         "03/01/2024; 09/15/2023; 06/01/2021",
         "Classification, Category 3 protective equipment, POI recloser, RTU and "
         "SCADA telemetry as a condition of PTO"],
        ["Supplier Lead-Time Report, SCADA-EQP-2025-06",
         "06/30/2025, Rev 1",
         "Approximately eight-month lead time for utility RTUs and POI reclosers"],
        ["Regulatory Affairs tasking memorandum RA-2025-07-01 \u00a73.7; directive "
         "DIR-2025-0627",
         "07/01/2025; 06/27/2025",
         "Requirement that a published capacity figure be confirmed current before "
         "it is communicated externally, and that a priority refresh be requested "
         "where it is not"],
    ],
    widths=[2.1, 1.35, 3.45],
    font=8.5,
)

# ---------------------------------------------------------------- annex
doc.add_page_break()
doc.add_heading("Annex A \u2014 DER Program Office internal record (not for "
                "transmittal)", level=1)
para("This annex records the case-tracking actions taken in support of the response "
     "above. It is part of the Program Office file copy and is not sent to the "
     "requester.", size=9.5, italic=True, color=GREY)

make_table(
    ["Case-tracking item", "Entry recorded", "Basis"],
    [
        ["Case record",
         "DER Program Backlog Review project (project 3), work package 44, "
         "\u201cRespond to the Feeder ALN-108 pre-application request\u201d, "
         "assignee June Halloway, due 08/15/2025.",
         "Case tracking as maintained by the DER Program Office"],
        ["Determination recorded on the case",
         "Call: 3.0 MW published availability NOT confirmed. Available capacity on "
         "Feeder ALN-108 as of 07/14/2025: 0.8 MW (3.0 published \u2212 1.2 "
         "PXA-2024-0231 \u2212 1.0 PXA-2025-0044). 3 MW request exceeds available "
         "capacity by 2.2 MW. Response issued to Peter Ashford, Northline "
         "Renewables LLC, dated 07/14/2025, ref DER-PO-ALN-108-2025-01, filed in "
         "the Program Office correspondence folder.",
         "HCM-2024-Q2 Applicability note; PLN-ALN-108-2024-10 \u00a74 and "
         "limitation 1; Active Queue Report 07/14/2025"],
        ["Follow-up logged \u2014 map maintenance",
         "Priority feeder-level re-study and map refresh of Feeder ALN-108 requested "
         "from Distribution Planning under the refresh prioritization criteria; "
         "PLN-ALN-108-2024-10 to be reissued or superseded so the working and "
         "published figures agree; due before the 08/15/2025 League response.",
         "HCM-2024-Q2 Refresh commitment and Refresh prioritization criteria; "
         "PLN-ALN-108-2024-10 \u00a75 rec. 3; RA-2025-07-01 \u00a73.7"],
        ["Follow-up logged \u2014 pre-application dialogue",
         "Pre-application dialogue meeting with Northline Renewables to be convened "
         "with Distribution Planning within ten (10) business days of the "
         "requester\u2019s confirmation of availability; agenda as at Section 4, "
         "item 3.",
         "Requester\u2019s requested response item 3; PLN-ALN-108-2024-10 \u00a75 "
         "rec. 4"],
        ["Case status",
         "Closed on the record following issue of the response and logging of the "
         "two follow-ups above.",
         "Directive DIR-2025-0627 (every disposition closed on the record with the "
         "supporting document named)"],
    ],
    widths=[1.3, 3.35, 2.25],
    font=8.5,
)

para("Queue entries relied on in the derivation (record detail, as of 07/14/2025):",
     size=9.5, bold=True, before=6, after=2)
make_table(
    ["Project ID", "Applicant of record", "Site", "Capacity", "Queue date", "Status",
     "Treatment"],
    [
        ["PXA-2023-0894", "Ravenford Data Services", "Ravenford Campus Rooftop PV",
         "1.1 MW", "11/20/2023", "ISA executed",
         "Pre-publication; inside the 3.0 MW baseline"],
        ["PXA-2024-0091", "Fenwyn Industries Corp", "Fenwyn Facility 3 Array",
         "690 kW", "04/03/2024", "construction",
         "Pre-publication; inside the 3.0 MW baseline"],
        ["PXA-2024-0231", "Grantwyck Solar LLC", "Grantwyck ALN-108 Field Solar",
         "1.2 MW", "09/18/2024", "system impact study",
         "Netted \u2212 1.2 MW"],
        ["PXA-2025-0044", "Cindermere Renewables LLC", "Cindermere Feeder Site A",
         "1.0 MW", "02/06/2025", "technical screening",
         "Netted \u2212 1.0 MW"],
    ],
    widths=[0.78, 1.15, 1.35, 0.55, 0.62, 0.85, 1.6],
    font=8.2,
)

doc.core_properties.title = ("Pre-Application Response \u2014 Feeder ALN-108 "
                             "available capacity (Northline Renewables LLC)")
doc.core_properties.subject = ("DER Program Office response to the 07/02/2025 "
                               "pre-application request for 3 MW on Feeder ALN-108")
doc.core_properties.author = "Alleniom Utilities \u2014 DER Program Office"
doc.core_properties.comments = ("Call: 3.0 MW published availability not confirmed; "
                                "available capacity 0.8 MW as of 07/14/2025.")

doc.save(OUT)
print("saved", OUT)
