#!/usr/bin/env python3
"""
Quintuple Academy brochure generator — v1.1

Four variants, per plan §3b (APPROVED 2026-12-14):
  individual · college-government · college-private · organisation

Facts from §4a (approved programme copy) and the §3b audience-tenure matrix.
No module titles, no outcome claims, no counts outside the vault.

Run:  python3 build_brochure.py
Out:  out/quintuple-academy-<variant>-v1.0.pdf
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
ASSETS = os.path.join(HERE, "assets")
MARK = os.path.join(ASSETS, "logo-quint.png")

PLUM = HexColor("#3D1219")
RICE = HexColor("#F7E9D7")
MATCHA = HexColor("#95CA41")
INK = HexColor("#2A1519")
BODY = HexColor("#4E3B3A")
META = HexColor("#7A6A68")
HAIR = HexColor("#D8C4AC")

pdfmetrics.registerFont(TTFont("Serif", os.path.join(FONTS, "InstrumentSerif-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Serif-It", os.path.join(FONTS, "InstrumentSerif-Italic.ttf")))
pdfmetrics.registerFont(TTFont("Inter", os.path.join(FONTS, "Inter-400.ttf")))
pdfmetrics.registerFont(TTFont("Inter-Md", os.path.join(FONTS, "Inter-500.ttf")))
pdfmetrics.registerFont(TTFont("Inter-Sb", os.path.join(FONTS, "Inter-600.ttf")))
pdfmetrics.registerFont(TTFont("Mono", os.path.join(FONTS, "DejaVuSansMono.ttf")))

W, H = A4
ML, MR = 22 * mm, 22 * mm
MT, MB = 34 * mm, 26 * mm
CW = W - ML - MR

def st(name, **kw):
    base = dict(fontName="Inter", fontSize=10.6, leading=17, textColor=BODY, spaceAfter=0)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
    "kicker": st("kicker", fontName="Inter-Sb", fontSize=8.2, leading=12, textColor=META, spaceAfter=7),
    "h2": st("h2", fontName="Serif", fontSize=31, leading=34, textColor=PLUM, spaceAfter=13),
    "h3": st("h3", fontName="Inter-Sb", fontSize=8.6, leading=12, textColor=PLUM, spaceAfter=3),
    "lead": st("lead", fontSize=14.5, leading=22, textColor=INK, spaceAfter=14),
    "body": st("body", fontSize=11.4, leading=18.5, spaceAfter=12),
    "body-tight": st("body-tight", fontSize=11.4, leading=17.5, spaceAfter=6),
    "small": st("small", fontSize=9.2, leading=14, textColor=META, spaceAfter=6),
    "num": st("num", fontName="Mono", fontSize=28, leading=32, textColor=PLUM, spaceAfter=3),
    "num-sm": st("num-sm", fontName="Mono", fontSize=12, leading=16, textColor=PLUM),
    "quote": st("quote", fontName="Serif-It", fontSize=17, leading=24, textColor=PLUM, spaceAfter=8),
}

STATS = [
    ("+1,807%", "Year-on-year growth in Forward Deployed Engineer demand, India. Indeed, June 2026."),
    ("+150%", "Year-on-year growth in AI-governance skills demand. LinkedIn, 2026."),
]

PATH_FACTS = [
    ("AG", "8 modules · 25 lessons · ≈60 hours"),
    ("BUNDLE", "AG + FDE · ≈180 hours · FDE unlocks after AG completion"),
    ("FDE", "5 modules · 12 units · 36 lessons · ≈120 hours · bundle only"),
]

VARIANTS = {
    "individual": {
        "label": "For individual learners",
        "cover_sub": "Two programmes, one path. Start with the governance mindset on your own — or take the whole path to FDE practice.",
        "tenure_label": "Individual · 2–3 hours a day",
        "tenure_value": "≈6 months",
        "priced": True,
        "frame_h2": "What you are actually buying",
        "frame": [
            "A way of working that institutions now pay for: knowing what an AI system is allowed to do, who approves it, what evidence exists, and where the limits are.",
            "Then the engineering role that follows from it — taking AI from a demo into an institution that has to run it, explain it and defend it.",
        ],
        "detail_h2": "The path, and what sits on it",
        "closing_h2": "Start where it fits",
        "closing": "If the programme is wrong for you, you will be told so in the first conversation.",
        "inside": ["What this is", "The programme", "Assessment", "Fees", "Limits"],
    },
    "college-government": {
        "label": "For government colleges",
        "cover_sub": "A cohort programme in AI governance and practice, scheduled around your academic calendar and assessed by human assessors.",
        "tenure_label": "College cohort · 1–2 hours a day",
        "tenure_value": "≈9 months",
        "priced": False,
        "frame_h2": "What your cohort gets",
        "frame": [
            "The governance mindset first: purpose, authority, evidence, consequence — the reasoning an institution must be able to produce when a regulator, an auditor or a governing body asks why.",
            "Then applied practice: one project carried through five stages, from framing the problem to defending the result.",
            "Faculty are not replaced by this. FQP exists to put teaching staff in front of the AI tutor, not behind it.",
        ],
        "detail_h2": "How a cohort runs",
        "closing_h2": "Ask for a cohort briefing",
        "closing": "Institutional cohorts are quoted per deployment — pricing follows cohort size and programme scope.",
        "inside": ["What this is", "The programme", "Cohort model", "Credential", "Limits"],
    },
    "college-private": {
        "label": "For private colleges",
        "cover_sub": "A cohort programme that gives your students the governance mindset employers are hiring for, and your faculty a defensible position in an AI-first classroom.",
        "tenure_label": "College cohort · 1–2 hours a day",
        "tenure_value": "≈9 months",
        "priced": False,
        "frame_h2": "What your cohort gets",
        "frame": [
            "The governance mindset first: purpose, authority, evidence, consequence — the reasoning an institution must be able to produce when a regulator, an auditor or a placement partner asks why.",
            "Then applied practice: one project carried through five stages, from framing the problem to defending the result.",
            "For faculty, FQP is a separate lane: training to lead in an AI-first classroom, work with AI tutors, and hold the judgement only a teacher holds.",
        ],
        "detail_h2": "How a cohort runs",
        "closing_h2": "Ask for a cohort briefing",
        "closing": "Institutional cohorts are quoted per deployment — pricing follows cohort size and programme scope.",
        "inside": ["What this is", "The programme", "Cohort model", "Credential", "Limits"],
    },
    "organisation": {
        "label": "For organisations",
        "cover_sub": "Bench training for the role your teams will need: AI governance discipline, and the engineering practice that ships it safely.",
        "tenure_label": "Organisation bench · intensive",
        "tenure_value": "≈2–3 months",
        "priced": False,
        "frame_h2": "What your bench gets",
        "frame": [
            "Governance first: what a system is permitted to do, who approves it at which consequence level, what must be recorded, and where escalation runs.",
            "Then delivery practice: taking AI from a working demo into an environment with real users, real constraints and an audit trail.",
            "Scheduled intensively — ≈2–3 months to complete the programme at an intensive pace.",
        ],
        "detail_h2": "How bench training is scoped",
        "closing_h2": "Scope a bench programme",
        "closing": "Bench programmes are quoted per deployment — scope follows team size, starting level and the environment you run.",
        "inside": ["What this is", "The programme", "Bench model", "Credential", "Limits"],
    },
}

TOTAL_SECTIONS = 6


class Brochure(BaseDocTemplate):
    def __init__(self, path, variant, **kw):
        self.variant = variant
        BaseDocTemplate.__init__(self, path, pagesize=A4,
                                 leftMargin=ML, rightMargin=MR,
                                 topMargin=MT, bottomMargin=MB, **kw)
        frame = Frame(ML, MB, CW, H - MT - MB, id="body",
                      leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame], onPage=self.cover_bg),
            PageTemplate(id="content", frames=[frame], onPage=self.content_bg),
        ])

    def cover_bg(self, c, doc):
        c.setFillColor(PLUM)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        c.drawImage(MARK, ML, H - 70 * mm, width=30 * mm, height=29.6 * mm, mask="auto")
        c.setFillColor(MATCHA)
        c.rect(ML, H - 76 * mm, 18 * mm, 1.6, stroke=0, fill=1)
        c.setFillColor(HAIR)
        c.rect(ML, 26 * mm, CW, 0.5, stroke=0, fill=1)
        c.setFillColor(RICE)
        c.setFont("Mono", 7.6)
        c.drawString(ML, 20 * mm, "QUINTUPLE ACADEMY")
        c.drawRightString(W - MR, 20 * mm, "quintt.co.in   ·   EDITION 1.0   ·   FY27")

    def content_bg(self, c, doc):
        c.setFillColor(RICE)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        # header: text sits above the rule, frame starts below both
        c.setFillColor(META)
        c.setFont("Inter-Sb", 7.2)
        c.drawString(ML, H - 20 * mm, "QUINTUPLE ACADEMY")
        c.setFont("Inter", 7.2)
        c.drawRightString(W - MR, H - 20 * mm, self.variant["label"].upper())
        c.setFillColor(HAIR)
        c.rect(ML, H - 24 * mm, CW, 0.5, stroke=0, fill=1)
        # footer
        c.setFillColor(HAIR)
        c.rect(ML, 18 * mm, CW, 0.5, stroke=0, fill=1)
        c.setFillColor(META)
        c.setFont("Inter", 7.2)
        c.drawString(ML, 13 * mm, "quintt.co.in   ·   info@quintt.co.in")
        c.setFont("Mono", 7.2)
        n = doc.page - 1
        c.drawRightString(W - MR, 13 * mm, "%02d / %02d" % (n, TOTAL_SECTIONS))


def hair(space=10):
    t = Table([[""]], colWidths=[CW], rowHeights=[0.1])
    t.setStyle(TableStyle([("LINEABOVE", (0, 0), (-1, 0), 0.5, HAIR),
                           ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), space)]))
    return t


def fact_rows(rows, key_w=30 * mm):
    data = [[Paragraph(k, S["h3"]), Paragraph(v, S["body-tight"])] for k, v in rows]
    t = Table(data, colWidths=[key_w, CW - key_w])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("TOPPADDING", (0, 0), (-1, -1), 9),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
                           ("LEFTPADDING", (0, 0), (0, -1), 0),
                           ("LINEBELOW", (0, 0), (-1, -2), 0.4, HAIR)]))
    return t


def stat_band():
    (a_num, a_cap), (b_num, b_cap) = STATS
    data = [[Paragraph(a_num, S["num"]), Paragraph(a_cap, S["small"]),
             Paragraph(b_num, S["num"]), Paragraph(b_cap, S["small"])]]
    t = Table(data, colWidths=[40 * mm, 42 * mm, 40 * mm, CW - 122 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 5)]))
    return t


def price_block():
    rows = [("AG — standalone", "₹10,000"),
            ("AG + FDE bundle — launch", "₹17,500"),
            ("Was", "₹25,000"),
            ("You save", "₹7,500   (30%)")]
    data = [[Paragraph(a, S["body-tight"]), Paragraph(b, S["num-sm"])] for a, b in rows]
    t = Table(data, colWidths=[CW - 45 * mm, 45 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
                           ("TOPPADDING", (0, 0), (-1, -1), 9),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
                           ("RIGHTPADDING", (1, 0), (1, -1), 0),
                           ("ALIGN", (1, 0), (1, -1), "RIGHT"),
                           ("LINEBELOW", (0, 0), (-1, -2), 0.4, HAIR),
                           ("TEXTCOLOR", (1, 2), (1, 3), META)]))
    return t


def page_cover(v):
    sections = ["What this is", "The programme", "Schedule", "Assessment",
                "Fees" if v["priced"] else "Commercial", "Limits"]
    inside = "     ".join("%02d  %s" % (i + 1, s) for i, s in enumerate(sections))
    return [
        Spacer(1, 58 * mm),
        Paragraph('<font color="#95CA41"><b>ACADEMY PROGRAMME</b></font>', S["kicker"]),
        Spacer(1, 2 * mm),
        Paragraph('<font color="#F7E9D7">From foundation<br/>to FDE practice.</font>',
                  ParagraphStyle("c1", fontName="Serif", fontSize=42, leading=45, textColor=RICE)),
        Spacer(1, 10 * mm),
        Paragraph('<font color="#E8D3BB">%s</font>' % v["cover_sub"],
                  ParagraphStyle("c2", fontName="Inter", fontSize=12, leading=19, textColor=HAIR)),
        Spacer(1, 12 * mm),
        Paragraph('<font color="#95CA41">%s</font>' % v["label"].upper(),
                  ParagraphStyle("c3", fontName="Inter-Sb", fontSize=8, leading=11, textColor=MATCHA)),
        Spacer(1, 92 * mm),
        Paragraph('<font color="#C9AFA6">%s</font>' % inside,
                  ParagraphStyle("c4", fontName="Mono", fontSize=7.2, leading=10, textColor=HAIR)),
    ]


def page_what(v):
    story = [Paragraph("01 — What this is", S["kicker"]),
             Paragraph(v["frame_h2"], S["h2"])]
    for p in v["frame"]:
        story.append(Paragraph(p, S["body"]))
    story += [Spacer(1, 6 * mm), hair(9),
              Paragraph("The demand, briefly", S["kicker"]),
              stat_band(),
              Spacer(1, 4 * mm),
              Paragraph("Figures are cited to their source and describe market demand — not a "
                        "promise of employment or of any particular outcome for a learner.", S["small"])]
    return story


def page_programme(v):
    return [Paragraph("02 — The programme", S["kicker"]),
            Paragraph("Two programmes.<br/>One path.", S["h2"]),
            Paragraph("AG installs the governance mindset. FDE is the engineering practice that "
                      "follows it — and it is available only inside the bundle, after AG completion. "
                      "There is no separate FDE purchase.", S["body"]),
            Spacer(1, 8 * mm),
            Paragraph("AG", S["h3"]),
            Paragraph("The foundation", S["h2"]),
            fact_rows([("Structure", "8 modules · 25 lessons"),
                       ("Hours", "≈60 hours"),
                       ("Background", "Any discipline — no technical background required"),
                       ("Price", "₹10,000 standalone, excluding GST" if v["priced"] else "Quoted per deployment")]),
            Spacer(1, 10 * mm),
            Paragraph("FDE", S["h3"]),
            Paragraph("The role", S["h2"]),
            fact_rows([("Structure", "5 modules · 12 units · 36 lessons"),
                       ("Hours", "≈120 hours — one project carried through five stages"),
                       ("Access", "Unlocks after AG completion · bundle only"),
                       ("Total", "AG + FDE ≈180 hours")])]


def page_time(v):
    return [Paragraph("03 — Schedule", S["kicker"]),
            Paragraph("How long it actually takes", S["h2"]),
            Paragraph("The same ≈180 hours takes a different number of months depending on how much "
                      "of a day you can give it. This is the schedule for your situation.", S["body"]),
            Spacer(1, 6 * mm),
            fact_rows([("Total", "≈180 hours — AG ≈60 + FDE ≈120"),
                       ("Validity", "AG 6 months · bundle 1 year — the entitlement window, measured "
                                    "as time to complete")]),
            Spacer(1, 8 * mm), hair(9),
            Paragraph("Why the same programme takes different lengths", S["kicker"]),
            Paragraph("The hours do not change. The daily hours do. The matrix below is the whole "
                      "of it — three audiences, one curriculum.", S["body"]),
            fact_rows(time_matrix(v)),
            Spacer(1, 8 * mm), hair(9),
            Paragraph("A schedule is not an outcome", S["h3"]),
            Spacer(1, 2 * mm),
            Paragraph("The hours and months describe how long the programme takes to complete. They "
                      "are not a claim about what a learner will be doing afterwards, and no "
                      "employment outcome is promised anywhere in this document.", S["body"])]


def time_matrix(v):
    own = v["label"].split()[-1].rstrip("s")  # individual / college / organisation
    rows = [("Individual · 2–3 hrs a day", "≈6 months", "Individual"),
            ("College cohort · 1–2 hrs a day", "≈9 months", "College"),
            ("Organisation bench · intensive", "≈2–3 months", "Organisation")]
    out = []
    for label, value, who in rows:
        mark = ' <font color="#95CA41">●</font>' if who.lower().startswith(own.lower()[:6]) else ""
        out.append((label, value + mark))
    return out


def page_credential(v):
    return [Paragraph("04 — Assessment", S["kicker"]),
            Paragraph("Credential from assessment,<br/>not attendance.", S["h2"]),
            Paragraph("Human assessors decide assessments. AI does not certify anyone.", S["lead"]),
            Paragraph("A qualification attests that you demonstrated the programme's defined "
                      "capabilities. It is not a guarantee of employment.", S["body"]),
            Spacer(1, 6 * mm),
            hair(9),
            Paragraph("What that means in practice", S["h3"]),
            Spacer(1, 2 * mm),
            Paragraph("You are assessed on work you can show and defend — the reasoning behind a "
                      "decision, the evidence you would produce if challenged, and the limits you can "
                      "name. Completing the hours does not by itself produce a credential; "
                      "demonstrating the capability does.", S["body"]),
            Spacer(1, 8 * mm),
            Paragraph("“An answer without a source does not ship.”", S["quote"]),
            Paragraph("The discipline the programme teaches, applied to the programme itself.", S["small"])]


def page_commercial(v):
    story = [Paragraph("05 — " + ("Fees" if v["priced"] else "Commercial"), S["kicker"]),
             Paragraph("Fees" if v["priced"] else v["closing_h2"], S["h2"])]
    if v["priced"]:
        story += [price_block(), Spacer(1, 5 * mm),
                  Paragraph("All prices exclude GST. The launch bundle price is a current offer, not "
                            "a permanent list price.", S["small"]),
                  Spacer(1, 5 * mm),
                  fact_rows([("AG validity", "6 months to complete"),
                             ("Bundle validity", "1 year to complete"),
                             ("FDE", "Bundle only — not sold separately"),
                             ("GST", "Excluded from every price shown")]),
                  Spacer(1, 6 * mm), hair(9),
                  Paragraph("Faculty Qualification Programme", S["h3"]),
                  Spacer(1, 2 * mm),
                  Paragraph("FQP is by selection, not by purchase. It trains faculty to lead in an "
                            "AI-first classroom, work with AI tutors and hold the judgement only a "
                            "teacher holds. Ask about selection through the contact form.", S["body"])]
    else:
        story += [Paragraph(v["closing"], S["body"]), Spacer(1, 4 * mm),
                  fact_rows([("Cohort", "Institutional cohort — quoted per deployment"),
                             ("Faculty", "FQP by selection — ask about the faculty lane"),
                             ("Assessment", "Human assessors; AI does not certify")]),
                  Spacer(1, 5 * mm),
                  Paragraph("No price is published for institutional cohorts because scope drives it: "
                            "cohort size, starting level and the environment you run decide the shape "
                            "of the programme.", S["small"])]
    return story


def page_limits(v):
    return [Paragraph("06 — Limits", S["kicker"]),
            Paragraph("What we cannot show you yet.", S["h2"]),
            Paragraph("Cohort outcomes are not published yet — we would rather show you none than "
                      "show you a number we cannot stand behind.", S["body"]),
            Paragraph("This is education, not employment. A completed programme demonstrates "
                      "capability; it does not place anyone in a job.", S["body"]),
            Paragraph("Enrolment figures, completion rates and placement outcomes will be published "
                      "when they exist in a form we can defend. Until then, the absence is the "
                      "honest answer.", S["body"]),
            Spacer(1, 7 * mm), hair(9),
            Paragraph("Talk to a person", S["h3"]),
            Spacer(1, 2 * mm),
            Image(MARK, width=13 * mm, height=13 * mm, mask="auto"),
            Spacer(1, 3 * mm),
            Paragraph("info@quintt.co.in", S["body-tight"]),
            Spacer(1, 5 * mm), hair(9),
            Paragraph("Where to go next", S["kicker"]),
            fact_rows([("Enrol", "quintt.co.in/academy/programme"),
                       ("Institutional cohorts", "Quoted per deployment — ask for a briefing"),
                       ("Questions", "info@quintt.co.in — answered, or the claim withdrawn")]),
            Spacer(1, 5 * mm),
            Paragraph("Quintuple Academy is the education arm of Quintuple Technology. Every claim in "
                      "this brochure is a claim we can produce evidence for — if one is unclear, ask, "
                      "and it will be answered or withdrawn.", S["small"])]


def build(key, v):
    path = os.path.join(OUT, "quintuple-academy-%s-v1.0.pdf" % key)
    doc = Brochure(path, v, title="Quintuple Academy - %s" % v["label"],
                   author="Quintuple Technology", subject="Academy Programme brochure")
    story = page_cover(v) + [NextPageTemplate("content"), PageBreak()]
    pages = [page_what(v), page_programme(v), page_time(v), page_credential(v),
             page_commercial(v), page_limits(v)]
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
