#!/usr/bin/env python3
"""
Quintuple Academy brochure generator — v2.0 (curriculum-first, 9 pages)

Sources:
  AG curriculum ...... 03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/
                       00_Programme-Definition/ag-programme-structure-and-learning-path-v1.0.md
  FDE curriculum ..... 12_Programmes/02_Forward-Deployed-Engineer-Programme/
                       00_Programme-Definition/fde-programme-structure-and-learning-path-v0.1.md
  Programme framing ... plan §4a (approved) · §3b (audience-tenure matrix)
  Platform ............ plan §3a (approved Academy copy)

Eight content pages. Curriculum occupies two of them, because the lessons are the product.
Run: python3 build_brochure_v2.py
"""

import os
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, Image, NextPageTemplate, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
OUT = os.path.join(HERE, "pdf")
MARK = os.path.join(HERE, "assets", "logo-quint.png")

PLUM = HexColor("#3D1219")
RICE = HexColor("#F7E9D7")
MATCHA = HexColor("#95CA41")
INK = HexColor("#2A1519")
BODY = HexColor("#4E3B3A")
META = HexColor("#7A6A68")
HAIR = HexColor("#D8C4AC")

for name, f in [("Serif", "InstrumentSerif-Regular.ttf"), ("Serif-It", "InstrumentSerif-Italic.ttf"),
                ("Inter", "Inter-400.ttf"), ("Inter-Md", "Inter-500.ttf"),
                ("Inter-Sb", "Inter-600.ttf"), ("Mono", "DejaVuSansMono.ttf")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONTS, f)))

W, H = A4
ML, MR = 22 * mm, 22 * mm
MT, MB = 34 * mm, 26 * mm
CW = W - ML - MR


def st(name, **kw):
    base = dict(fontName="Inter", fontSize=10.2, leading=16.5, textColor=BODY, spaceAfter=0)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "kicker": st("kicker", fontName="Inter-Sb", fontSize=8.2, leading=12, textColor=META, spaceAfter=7),
    "h2": st("h2", fontName="Serif", fontSize=29, leading=32, textColor=PLUM, spaceAfter=12),
    "h2-sm": st("h2-sm", fontName="Serif", fontSize=21, leading=24, textColor=PLUM, spaceAfter=8),
    "h3": st("h3", fontName="Inter-Sb", fontSize=8.6, leading=12, textColor=PLUM, spaceAfter=3),
    "lead": st("lead", fontSize=13.5, leading=20, textColor=INK, spaceAfter=12),
    "body": st("body", fontSize=10.2, leading=16.5, spaceAfter=10),
    "body-tight": st("body-tight", fontSize=10.2, leading=16, spaceAfter=4),
    "small": st("small", fontSize=8.7, leading=13, textColor=META, spaceAfter=5),
    "lesson": st("lesson", fontSize=8.4, leading=13, textColor=BODY, spaceAfter=2),
    "num": st("num", fontName="Mono", fontSize=24, leading=28, textColor=PLUM, spaceAfter=3),
    "num-sm": st("num-sm", fontName="Mono", fontSize=11, leading=15, textColor=PLUM),
    "map": st("map", fontSize=9.0, leading=12.5),
    "quote": st("quote", fontName="Serif-It", fontSize=16, leading=22, textColor=PLUM, spaceAfter=6),
    "big": st("big", fontName="Serif", fontSize=19, leading=23, textColor=PLUM, spaceAfter=1),
}

AG_MODULES = [
    ("01", "AI as an organisational system", 6,
     ["Beyond the model", "AI in organisational workflows", "Understanding an AI use case"]),
    ("02", "AI governance and accountability", 7,
     ["What AI governance is", "Accountability and authority", "Governance across the lifecycle"]),
    ("03", "AI risk literacy", 8,
     ["Understanding AI risk", "Identifying and prioritising risks", "Treatment and residual risk"]),
    ("04", "Data governance for AI", 7,
     ["Data foundations", "Quality, access and appropriate use", "Privacy and data responsibilities"]),
    ("05", "Governance architecture and controls", 9,
     ["From principles to architecture", "Decision and approval boundaries", "Controls and evidence",
      "Oversight, exceptions and escalation"]),
    ("06", "Standards, law and regulatory context", 7,
     ["Law, regulation, guidance and standards", "Indian context", "Selected global frameworks"]),
    ("07", "Operating and improving governance", 6,
     ["Monitoring controls and evidence", "Incidents and escalation", "Change and improvement"]),
    ("08", "Applied project and professional review", 10,
     ["Project framing", "Integrated design", "Professional review"]),
]

FDE_MODULES = [
    ("01", "Foundations and core engineering", 6,
     [("F1.1", "Python · TypeScript and JSON · Git, tests and repeatability"),
      ("F1.2", "HTTP services · async and production hygiene · model selection")]),
    ("02", "Applied AI and agentic systems", 9,
     [("F2.1", "Task specification · examples and context · structured outputs"),
      ("F2.2", "Ingestion and chunking · embeddings and retrieval · grounded generation"),
      ("F2.3", "Retrieval quality · tools and loops · multi-agent patterns")]),
    ("03", "Enterprise integration and architecture", 6,
     [("F3.1", "Integration patterns · reliability and contracts · identity and authorisation"),
      ("F3.2", "Boundaries and deployment · cloud and containers · resilience")]),
    ("04", "Evaluation, safety and observability", 6,
     [("F4.1", "Evaluation from intended use · RAG and agent evaluation · security and privacy"),
      ("F4.2", "Logs, metrics and traces · release gates · incident response")]),
    ("05", "Commercialisation and value", 9,
     [("F5.1", "Workflow discovery · process mapping · success criteria and scope"),
      ("F5.2", "Communication · objections and change control · value realisation"),
      ("F5.3", "Validation · demonstration and executive narrative · handover")]),
]

STATS = [
    ("+1,807%", "Year-on-year growth in Forward Deployed Engineer demand, India.", "Indeed, June 2026"),
    ("+729%", "Year-on-year growth in FDE demand, globally.", "Indeed, April 2026"),
    ("+150%", "Year-on-year growth in demand for AI-governance skills.", "LinkedIn, 2026"),
    ("60%", "of the Fortune 118 will have appointed a head of AI governance by end-2026.", "Forrester"),
]

METHOD = ["Purpose", "Authority", "Evidence", "Consequence"]

VARIANTS = {
    "individual": {
        "label": "For individual learners",
        "cover_sub": "Eight modules of AI governance, then five modules of engineering practice. "
                     "Start with the foundation on your own, or take the whole path.",
        "who": "For people who will have to answer for how AI is used — analysts, managers, "
               "consultants, teachers, and engineers moving into the role.",
        "tenure_line": "At 2–3 hours a day: ≈6 months",
        "priced": True,
        "closing_h2": "Start where it fits",
        "closing": "If the programme is wrong for you, you will be told so in the first conversation.",
    },
    "college-government": {
        "label": "For government colleges",
        "cover_sub": "Eight modules of AI governance and five of engineering practice, scheduled "
                     "around your academic calendar and assessed by human assessors.",
        "who": "For institutions that must show how AI is governed before they permit it — and for "
               "the students who will be asked to operate it.",
        "tenure_line": "At 1–2 hours a day: ≈9 months",
        "priced": False,
        "closing_h2": "Ask for a cohort briefing",
        "closing": "Institutional cohorts are quoted per deployment — pricing follows cohort size "
                   "and programme scope.",
    },
    "college-private": {
        "label": "For private colleges",
        "cover_sub": "Eight modules of AI governance and five of engineering practice, giving your "
                     "students the discipline employers are hiring for.",
        "who": "For institutions competing on placement outcomes — and for faculty who need a "
               "position on AI that holds up in front of a classroom.",
        "tenure_line": "At 1–2 hours a day: ≈9 months",
        "priced": False,
        "closing_h2": "Ask for a cohort briefing",
        "closing": "Institutional cohorts are quoted per deployment — pricing follows cohort size "
                   "and programme scope.",
    },
    "organisation": {
        "label": "For organisations",
        "cover_sub": "Bench training in AI governance and engineering practice, scheduled "
                     "intensively around your delivery calendar.",
        "who": "For teams that already run AI pilots and need people who can govern them — and "
               "deliver the next one properly.",
        "tenure_line": "Intensive: ≈2–3 months",
        "priced": False,
        "closing_h2": "Scope a bench programme",
        "closing": "Bench programmes are quoted per deployment — scope follows team size, starting "
                   "level and the environment you run.",
    },
}

SECTIONS = ["What it is", "Learning path", "AI Governance", "FDE", "Demand",
            "Outcomes", "Fees"]
N_SECTIONS = 7


class Brochure(BaseDocTemplate):
    def __init__(self, path, variant, **kw):
        self.variant = variant
        BaseDocTemplate.__init__(self, path, pagesize=A4, leftMargin=ML, rightMargin=MR,
                                 topMargin=MT, bottomMargin=MB, **kw)
        frame = Frame(ML, MB, CW, H - MT - MB, id="body", leftPadding=0, rightPadding=0,
                      topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="cover", frames=[frame], onPage=self.cover_bg),
                               PageTemplate(id="content", frames=[frame], onPage=self.content_bg)])

    def cover_bg(self, c, doc):
        c.setFillColor(PLUM)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        c.drawImage(MARK, ML, H - 68 * mm, width=28 * mm, height=27.6 * mm, mask="auto")
        c.setFillColor(MATCHA)
        c.rect(ML, H - 74 * mm, 18 * mm, 1.6, stroke=0, fill=1)
        c.setFillColor(HAIR)
        c.rect(ML, 26 * mm, CW, 0.5, stroke=0, fill=1)
        c.setFillColor(RICE)
        c.setFont("Mono", 7.6)
        c.drawString(ML, 20 * mm, "QUINTUPLE ACADEMY")
        c.drawRightString(W - MR, 20 * mm, "quintt.co.in   ·   EDITION 2.0   ·   FY27")

    def content_bg(self, c, doc):
        c.setFillColor(RICE)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(META)
        c.setFont("Inter-Sb", 7.2)
        c.drawString(ML, H - 20 * mm, "QUINTUPLE ACADEMY")
        c.setFont("Inter", 7.2)
        c.drawRightString(W - MR, H - 20 * mm, self.variant["label"].upper())
        c.setFillColor(HAIR)
        c.rect(ML, H - 24 * mm, CW, 0.5, stroke=0, fill=1)
        c.rect(ML, 18 * mm, CW, 0.5, stroke=0, fill=1)
        c.setFillColor(META)
        c.setFont("Inter", 7.2)
        c.drawString(ML, 13 * mm, "quintt.co.in   ·   info@quintt.co.in")
        c.setFont("Mono", 7.2)
        c.drawRightString(W - MR, 13 * mm, "%02d / %02d" % (doc.page - 1, N_SECTIONS))


def hair(space=10):
    t = Table([[""]], colWidths=[CW], rowHeights=[0.1])
    t.setStyle(TableStyle([("LINEABOVE", (0, 0), (-1, 0), 0.6, HAIR), ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), space)]))
    return t


def fact_rows(rows, key_w=30 * mm, pad=9):
    data = [[Paragraph(k, S["h3"]), Paragraph(v, S["body-tight"])] for k, v in rows]
    t = Table(data, colWidths=[key_w, CW - key_w])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), pad),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), pad), ("LEFTPADDING", (0, 0), (0, -1), 0),
                           ("LINEBELOW", (0, 0), (-1, -2), 0.4, HAIR)]))
    return t


def numbered(rows, num_w=11 * mm):
    data = [[Paragraph("%02d" % i, S["num-sm"]),
             Paragraph("<b>%s</b><br/>%s" % (h, t), S["body-tight"])] for i, (h, t) in enumerate(rows, 1)]
    t = Table(data, colWidths=[num_w, CW - num_w])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 7),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 7), ("LEFTPADDING", (0, 0), (0, -1), 0),
                           ("LINEBELOW", (0, 0), (-1, -2), 0.4, HAIR)]))
    return t


def module_table(modules, units=False, headers=("MODULE", "LESSONS", "HOURS")):
    """Mono number · module title + lesson (or unit) list · count at right."""
    num_w, hr_w = 17 * mm, 20 * mm
    data = [[Paragraph(headers[0], S["h3"]), Paragraph(headers[1], S["h3"]),
             Paragraph(headers[2], S["h3"])]]
    for num, title, count, lessons in modules:
        right = Paragraph('<font name="Mono" size=8.4 color="#3D1219">%d</font>' % count, S["num-sm"])
        left = [Paragraph("<b>%s</b>" % title, S["body-tight"]), Spacer(1, 1.2 * mm)]
        if units:
            for code, subjects in lessons:
                left.append(Paragraph('<font name="Mono" size=7.4 color="#7A6A68">%s</font>  %s'
                                      % (code, subjects), S["lesson"]))
        else:
            left.append(Paragraph(" · ".join(lessons), S["lesson"]))
        data.append([Paragraph(num, S["num-sm"]), left, right])
    t = Table(data, colWidths=[num_w, CW - num_w - hr_w, hr_w])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("TOPPADDING", (0, 0), (-1, 0), 0), ("BOTTOMPADDING", (0, 0), (-1, 0), 5),
                           ("TOPPADDING", (0, 1), (-1, -1), 5), ("BOTTOMPADDING", (0, 1), (-1, -1), 5),
                           ("LEFTPADDING", (0, 0), (0, -1), 0), ("RIGHTPADDING", (2, 0), (2, -1), 0),
                           ("ALIGN", (2, 0), (2, -1), "RIGHT"),
                           ("LINEBELOW", (0, 0), (-1, 0), 0.6, HAIR),
                           ("LINEBELOW", (0, 1), (-1, -2), 0.4, HAIR)]))
    return t


def method_band():
    cells = [Paragraph(w, S["big"]) for w in METHOD]
    t = Table([cells], colWidths=[CW / 4.0] * 4)
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                           ("LINEBELOW", (0, -1), (-1, -1), 1.4, MATCHA)]))
    return t


def stat_grid():
    cells = [[Paragraph(b, S["num"]), Paragraph(c, S["body-tight"]), Paragraph(s, S["small"])]
             for b, c, s in STATS]
    left = Table([[c] for c in cells[:2]], colWidths=[(CW - 8 * mm) / 2])
    right = Table([[c] for c in cells[2:]], colWidths=[(CW - 8 * mm) / 2])
    for tbl in (left, right):
        tbl.setStyle(TableStyle([("TOPPADDING", (0, 0), (-1, -1), 0), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                 ("BOTTOMPADDING", (0, 0), (-1, -1), 9)]))
    t = Table([[left, right]], colWidths=[(CW - 8 * mm) / 2, (CW - 8 * mm) / 2])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (0, 0), 8 * mm)]))
    return t


def path_band():
    """AG -> bundle -> professional review. One row, no nested tables."""
    cells = [
        "<b>AG</b><br/><font size=7.6 color='#7A6A68'>8 modules · 25 lessons<br/>≈60 hours · standalone</font>",
        "<b>AG + FDE</b><br/><font size=7.6 color='#7A6A68'>5 modules · 12 units · 36 lessons<br/>≈180 hours · bundle</font>",
        "<b>Professional review</b><br/><font size=7.6 color='#7A6A68'>Human assessors<br/>Certificate on passing</font>",
    ]
    toks = []
    for i, c in enumerate(cells):
        toks.append(Paragraph(c, S["body-tight"]))
        if i < len(cells) - 1:
            toks.append(Paragraph('<font name="Mono" size=15 color="#95CA41">→</font>', S["big"]))
    widths = [(CW - 16 * mm) / 3, 8 * mm, (CW - 16 * mm) / 3, 8 * mm, (CW - 16 * mm) / 3]
    t = Table([toks], colWidths=widths)
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("ALIGN", (1, 0), (1, -1), "CENTER"), ("ALIGN", (3, 0), (3, -1), "CENTER"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 11), ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
                           ("LINEABOVE", (0, 0), (-1, 0), 0.6, HAIR),
                           ("LINEBELOW", (0, 0), (-1, 0), 0.6, HAIR)]))
    return t


def strip(text):
    """A horizontal sequence on a tinted band, with a matcha edge."""
    t = Table([[Paragraph('<font name="Mono" size=8.2 color="#3D1219">%s</font>' % text, S["body-tight"])]],
              colWidths=[CW])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), HexColor("#EFDCC6")),
                           ("LEFTPADDING", (0, 0), (-1, -1), 5 * mm),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 5 * mm),
                           ("TOPPADDING", (0, 0), (-1, -1), 5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                           ("LINEBEFORE", (0, 0), (0, -1), 1.6, MATCHA)]))
    return t


def page_cover(v):
    inside = "&nbsp;&nbsp;&nbsp;".join("%02d %s" % (i + 1, s) for i, s in enumerate(SECTIONS))
    return [Spacer(1, 44 * mm),
            Paragraph('<font color="#95CA41"><b>ACADEMY PROGRAMME</b></font>', S["kicker"]),
            Spacer(1, 3 * mm),
            Paragraph('<font color="#F7E9D7">From foundation<br/>to FDE practice.</font>',
                      ParagraphStyle("c1", fontName="Serif", fontSize=41, leading=44, textColor=RICE)),
            Spacer(1, 9 * mm),
            Paragraph('<font color="#E8D3BB">%s</font>' % v["cover_sub"],
                      ParagraphStyle("c2", fontName="Inter", fontSize=11.6, leading=18, textColor=HAIR)),
            Spacer(1, 9 * mm),
            Paragraph('<font color="#95CA41">%s</font>' % v["label"].upper(),
                      ParagraphStyle("c3", fontName="Inter-Sb", fontSize=8, leading=11, textColor=MATCHA)),
            Spacer(1, 20 * mm),
            Paragraph('<font color="#E8D3BB">Twenty-five lessons of governance.<br/>'
                      'Thirty-six of engineering practice.</font>',
                      ParagraphStyle("c5", fontName="Serif", fontSize=18, leading=24, textColor=HAIR)),
            Spacer(1, 40 * mm),
            Paragraph('<font color="#C9AFA6">%s</font>' % inside,
                      ParagraphStyle("c4", fontName="Mono", fontSize=7.0, leading=14, textColor=HAIR))]


def page_programme(v):
    return [Paragraph("01 — What it is", S["kicker"]),
            Paragraph("Two programmes.<br/>One path.", S["h2"]),
            Paragraph("Quintuple Academy teaches how AI is governed before it is used: who authorises "
                      "a system, what evidence proves it worked, and where a human must decide. AG is "
                      "that foundation. FDE is the engineering practice that follows it.", S["body"]),
            Spacer(1, 5 * mm),
            path_band(),
            Spacer(1, 6 * mm),
            Paragraph("Who this is for", S["kicker"]),
            Paragraph(v["who"], S["body"]),
            Paragraph("Out of scope", S["kicker"]),
            Paragraph("No-code wrappers and consumer prompt tools. If the output has to survive an audit "
                      "or an institutional sign-off, it is in scope.", S["body"]),
            Spacer(1, 4 * mm),
            fact_rows([("Entry", "AG has no technical prerequisite — any discipline"),
                       ("FDE access", "Unlocks after AG completion · bundle only, never sold separately"),
                       ("Your schedule", v["tenure_line"]),
                       ("Validity", "AG 6 months · bundle 1 year — time to complete")], pad=6),
            Spacer(1, 4 * mm),
            Paragraph("How it runs", S["kicker"]),
            fact_rows([("Lessons", "Written English master, with prepared audio — not slide decks"),
                       ("Tutor", "Live voice tutor 4:30–6:30 PM IST, plus tutor-led sessions at milestones"),
                       ("Assessment", "Human assessors decide. AI does not certify anyone")], pad=6)]


def path_map():
    """Two programme columns, aligned counts. Five columns, no nesting."""
    ag = [("M%s" % n, t, "%dh" % h) for n, t, h, _ in AG_MODULES]
    fde = [("M%s" % n, t, "%d" % c) for n, t, c, _ in FDE_MODULES]
    small = '<font name="Mono" size=7.3 color="#7A6A68">%s</font>'
    count = '<font name="Mono" size=7.3 color="#95CA41">%s</font>'
    rows = [[Paragraph("AI GOVERNANCE · 8 MODULES · ≈60h", S["h3"]), "", "",
             Paragraph("FDE · 5 MODULES · ≈120h", S["h3"]), ""]]
    for i in range(max(len(ag), len(fde))):
        if i < len(ag):
            c, t, k = ag[i]
            rows.append([Paragraph(small % c + "&nbsp;&nbsp;" + t, S["map"]),
                         Paragraph(count % k, S["body-tight"]), "",
                         Paragraph("", S["body-tight"]), Paragraph("", S["body-tight"])])
        else:
            rows.append([Paragraph("", S["body-tight"]), Paragraph("", S["body-tight"]), "",
                         Paragraph("", S["body-tight"]), Paragraph("", S["body-tight"])])
        if i < len(fde):
            c, t, k = fde[i]
            row = rows[-1]
            row[3] = Paragraph(small % c + "&nbsp;&nbsp;" + t, S["map"])
            row[4] = Paragraph(count % k, S["body-tight"])
    widths = [70 * mm, 9 * mm, 6 * mm, 66 * mm, 9 * mm]
    t = Table(rows, colWidths=widths)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("SPAN", (0, 0), (1, 0)), ("SPAN", (3, 0), (4, 0)),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("LEFTPADDING", (1, 0), (1, -1), 2 * mm), ("LEFTPADDING", (4, 0), (4, -1), 2 * mm),
        ("TOPPADDING", (0, 0), (-1, 0), 0), ("BOTTOMPADDING", (0, 0), (-1, 0), 5),
        ("TOPPADDING", (0, 1), (-1, -1), 4), ("BOTTOMPADDING", (0, 1), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, 0), 0.6, HAIR),
        ("LINEBELOW", (0, 1), (-1, -2), 0.3, HAIR),
        ("LINEBEFORE", (2, 0), (2, -1), 0.5, HAIR),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"), ("ALIGN", (4, 0), (4, -1), "RIGHT"),
    ]))
    return t


def page_path(v):
    return [Paragraph("02 — Learning path", S["kicker"]),
            Paragraph("The whole route,<br/>on one page.", S["h2"]),
            Paragraph("AG is eight modules ending in an applied project and a professional review. FDE "
                      "is five modules carrying one application from an empty repository to a handover. "
                      "You may stop after AG. FDE opens from there.", S["body"]),
            Spacer(1, 4 * mm),
            path_map(),
            Spacer(1, 3 * mm),
            Paragraph("Right-hand figures: learner hours for AG, lessons for FDE. AG is standalone.", S["small"]),
            Spacer(1, 5 * mm),
            hair(9),
            Paragraph("The method in every module, of both programmes", S["kicker"]),
            method_band(),
            Spacer(1, 3 * mm),
            Paragraph("Not a framework to memorise — four questions asked of every AI system, in order. "
                      "The work does not move on until each has an answer on the record.", S["body"]),
            Spacer(1, 2 * mm),
            Paragraph("“The thing you are learning is the thing you are using.”", S["quote"])]


def page_ag(v):
    return [Paragraph("03 — AI Governance", S["kicker"]),
            Paragraph("Eight modules.<br/>Twenty-five lessons.", S["h2"]),
            Paragraph("≈60 hours. Every lesson combines explanation, a worked example, practice and "
                      "tutor support — not a fixed-length recording.", S["body"]),
            Spacer(1, 4 * mm),
            module_table(AG_MODULES, headers=("MODULE", "LESSON TITLES", "HOURS")),
            Spacer(1, 3 * mm),
            Paragraph("M8 is a project, not three lectures: framing, integrated design, and a professional "
                      "review with a human assessor.", S["small"]),
            Spacer(1, 2 * mm),
            strip("Explanation  →  Worked example  →  Practice  →  Tutor support  →  Feedback")]


def page_fde(v):
    return [Paragraph("04 — Forward Deployed Engineering", S["kicker"]),
            Paragraph("Five modules.<br/>One project, start to finish.", S["h2"]),
            Paragraph("≈120 hours across 12 units and 36 lessons. Little or no programming to start: you "
                      "learn to specify, build with coding agents, inspect what they produce and explain "
                      "the result.", S["body"]),
            Spacer(1, 4 * mm),
            module_table(FDE_MODULES, units=True, headers=("MODULE", "UNITS AND SUBJECTS", "LESSONS")),
            Spacer(1, 3 * mm),
            Paragraph("The same fictional application runs through all five modules. No real employer "
                      "data, customer secrets or paid services are required at any point.", S["small"]),
            Spacer(1, 4 * mm),
            Paragraph("The project, stage by stage", S["kicker"]),
            strip("Repository  →  Applied AI  →  Enterprise integration  →  Tests and safeguards  →  Handover"),
            Spacer(1, 3 * mm),
            Paragraph("You finish with a repository you can run, artefacts you can show, and the "
                      "reasoning behind every choice in them.", S["small"])]


def page_demand(v):
    return [Paragraph("05 — Market demand", S["kicker"]),
            Paragraph("Demand is for people who can<br/>govern, not just operate.", S["h2"]),
            Paragraph("Two roles are growing at once: the governance role that decides what AI may do, "
                      "and the engineering role that ships it. The programme is built for both, in that "
                      "order.", S["body"]),
            Spacer(1, 4 * mm),
            stat_grid(),
            Spacer(1, 2 * mm),
            fact_rows([("AG → governance",
                        "Deciding what a system may do, at which consequence level, with what evidence."),
                       ("AG + FDE → engineering",
                        "Embedding with an institution and taking AI from demo to running system. "
                        "Palantir, OpenAI, Anthropic, Google and Databricks hire this as Forward Deployed "
                        "Engineer.")], pad=6),
            Spacer(1, 4 * mm),
            Paragraph("How to read these figures", S["kicker"]),
            fact_rows([("Postings, not salaries", "Growth in advertised roles — not pay, and not a "
                                                 "forecast for any individual learner."),
                       ("Small base", "A large percentage on a young role still means a small number of "
                                      "posts. Read it as direction, not volume."),
                       ("Skills, not titles", "The governance figure measures demand for the skill, not a "
                                              "job title you can search for.")], pad=6)]


def page_leave(v):
    rows = [("Take a use case apart", "Purpose, people, decisions — and what happens when it fails."),
            ("Prioritise risk proportionately", "Which risks matter at which consequence level, and why."),
            ("Build something an institution can adopt", "Because the reasoning is written down and can "
                                                         "be defended."),
            ("Defend the limits", "Say what the system cannot do, and where a human must decide.")]
    if v["priced"]:
        rows.append(("Ship with coding agents", "From no programming to a working build: frame it, ship "
                                                "it, test it, explain the adoption."))
    return [Paragraph("06 — What you leave with", S["kicker"]),
            Paragraph("Work you can show, and<br/>the reasoning to defend it.", S["h2"]),
            numbered(rows),
            Spacer(1, 4 * mm),
            Paragraph("What you hand over", S["kicker"]),
            fact_rows([("Use-case map", "People, decisions and failure modes on one page — the record a "
                                        "governance decision rests on."),
                       ("Risk and treatment log", "Which risks matter, what you did about them, what "
                                                  "remains."),
                       ("Control and evidence design", "Who approves, what proof is kept, where a human "
                                                       "must decide."),
                       ("Professional review", "You defend the design to a human assessor. That is what "
                                               "the qualification rests on.")], pad=6),
            Spacer(1, 3 * mm),
            Paragraph("A qualification attests that you demonstrated the programme's defined capabilities, "
                      "decided by human assessors. It is not a guarantee of employment, and this brochure "
                      "promises no placement outcome.", S["small"]),
            Spacer(1, 5 * mm),
            hair(9),
            Paragraph("“If we cannot evidence it, we do not claim it.”", S["quote"]),
            Paragraph("The same test applies to your work: every control you design has to survive someone "
                      "asking what proves it.", S["small"])]


def price_block(priced=True):
    if priced:
        rows = [("AG — standalone", "₹10,000"),
                ("AG + FDE bundle — launch", "₹17,500"),
                ("Was ₹25,000  ·  you save ₹7,500 (30%)", "")]
        data = []
        for a, b in rows:
            if b:
                data.append([Paragraph(a, S["body-tight"]),
                             Paragraph('<font name="Mono" size=11 color="#3D1219">%s</font>' % b, S["body-tight"])])
            else:
                data.append([Paragraph(a, S["small"]), Paragraph("", S["small"])])
        t = Table(data, colWidths=[CW - 40 * mm, 40 * mm])
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "BOTTOM"), ("TOPPADDING", (0, 0), (-1, -1), 9),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (1, 0), (1, -1), 0),
                               ("ALIGN", (1, 0), (1, -1), "RIGHT"),
                               ("LINEBELOW", (0, 0), (-1, -2), 0.4, HAIR),
                               ("TOPPADDING", (0, 2), (-1, 2), 4), ("BOTTOMPADDING", (0, 2), (-1, 2), 4)]))
        return t
    return fact_rows([("Cohort", "Quoted per deployment — scope follows cohort size and programme"),
                      ("Faculty", "FQP by selection — the faculty lane runs alongside the learner lane")], pad=6)


def page_closer(v):
    story = [Paragraph("07 — " + ("Fees, limits, contact" if v["priced"] else "Commercial, limits, contact"),
                       S["kicker"]),
             Paragraph("What it costs.<br/>What it does not promise." if v["priced"]
                       else "Scoped per deployment.<br/>What we do not promise.", S["h2"])]
    story += [price_block(v["priced"])]
    if v["priced"]:
        story += [Paragraph("All prices exclude GST. The launch bundle price is a current offer, not a "
                            "permanent list price.", S["small"])]
    story += [Spacer(1, 3 * mm),
              Paragraph("The fee covers" if v["priced"] else "Included in every deployment", S["kicker"]),
              fact_rows([("Included", "Every lesson and its practice · live tutor window · assessment and "
                                      "professional review · the certificate on passing"),
                         ("FDE", "Bundle only — never sold separately"),
                         ("Validity", "AG 6 months · bundle 1 year, measured as time to complete")], pad=6),
              Spacer(1, 4 * mm), hair(9),
              Paragraph("Limits", S["kicker"]),
              Paragraph("Cohort outcomes are not published yet — we would rather show you none than show "
                        "you a number we cannot stand behind. This is education, not employment: the "
                        "programme demonstrates capability and places nobody in a job.", S["body"]),
              Paragraph("Enrolment, completion and placement figures will be published when they exist in "
                        "a form we can defend. Until then, the absence is the honest answer.", S["small"]),
              Spacer(1, 4 * mm), hair(9),
              Paragraph("Every claim in this brochure is one we can produce evidence for. Module and lesson "
                        "titles are current as at Edition 2.0 and may evolve.", S["small"]),
              Spacer(1, 5 * mm)]
    img = Image(MARK, width=17 * mm, height=16.7 * mm, mask="auto")
    img.hAlign = "LEFT"
    rice = ParagraphStyle("rice", fontName="Inter", fontSize=10.5, leading=16, textColor=HAIR)
    block = Table([[img], [Spacer(1, 1)],
                   [Paragraph('<font name="Mono" size=11 color="#F7E9D7">info@quintt.co.in</font>', rice)],
                   [Paragraph('<font color="#F7E9D7"><b>Quintuple Technology</b> · Chennai, India</font>', rice)],
                   [Paragraph('<font color="#D8C4AC" size=9>Talk to a person before you pay for anything.</font>', rice)]],
                  colWidths=[CW])
    block.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), PLUM),
                               ("LEFTPADDING", (0, 0), (-1, -1), 7 * mm),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 7 * mm),
                               ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
                               ("TOPPADDING", (0, 0), (0, 0), 6 * mm),
                               ("BOTTOMPADDING", (0, -1), (-1, -1), 6 * mm)]))
    story += [block]
    return story


def build(key, v):
    path = os.path.join(OUT, "quintuple-academy-%s-v2.0.pdf" % key)
    doc = Brochure(path, v, title="Quintuple Academy - %s" % v["label"],
                   author="Quintuple Technology", subject="Academy Programme brochure")
    story = page_cover(v) + [NextPageTemplate("content"), PageBreak()]
    pages = [page_programme(v), page_path(v), page_ag(v), page_fde(v), page_demand(v),
             page_leave(v), page_closer(v)]
    for i, page in enumerate(pages):
        story += page
        if i < len(pages) - 1:
            story.append(PageBreak())
    doc.build(story)
    return path


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for key, v in VARIANTS.items():
        p = build(key, v)
        print("built", os.path.basename(p), os.path.getsize(p) // 1024, "KB")
