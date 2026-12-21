#!/usr/bin/env python3
"""
Quintuple Academy brochure generator — v1.1 (expanded)

Four variants per plan §3b: individual · college-government · college-private · organisation.
Content follows the four questions a buyer carries:
  what the programme is · where you learn it · what the market wants · what you leave with

Facts from §4a (approved programme copy), §3a (approved Academy copy) and the §3b
audience-tenure matrix. No module titles, no outcome promises, no invented numbers.
"""

import os
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, Image, KeepTogether, NextPageTemplate,
                                PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle)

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
    base = dict(fontName="Inter", fontSize=10.4, leading=17, textColor=BODY, spaceAfter=0)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "kicker": st("kicker", fontName="Inter-Sb", fontSize=8.2, leading=12, textColor=META, spaceAfter=7),
    "h2": st("h2", fontName="Serif", fontSize=30, leading=33, textColor=PLUM, spaceAfter=13),
    "h2-sm": st("h2-sm", fontName="Serif", fontSize=22, leading=25, textColor=PLUM, spaceAfter=9),
    "h3": st("h3", fontName="Inter-Sb", fontSize=8.6, leading=12, textColor=PLUM, spaceAfter=3),
    "lead": st("lead", fontSize=14, leading=21, textColor=INK, spaceAfter=13),
    "body": st("body", fontSize=10.4, leading=17, spaceAfter=11),
    "body-tight": st("body-tight", fontSize=10.4, leading=16.5, spaceAfter=5),
    "small": st("small", fontSize=9, leading=13.5, textColor=META, spaceAfter=6),
    "num": st("num", fontName="Mono", fontSize=25, leading=29, textColor=PLUM, spaceAfter=3),
    "num-sm": st("num-sm", fontName="Mono", fontSize=12, leading=16, textColor=PLUM),
    "quote": st("quote", fontName="Serif-It", fontSize=17, leading=24, textColor=PLUM, spaceAfter=8),
    "big": st("big", fontName="Serif", fontSize=26, leading=30, textColor=PLUM, spaceAfter=2),
}

# ---- approved facts -------------------------------------------------------
STATS = [
    ("+1,807%", "Year-on-year growth in Forward Deployed Engineer demand, India.",
     "Indeed, June 2026"),
    ("+729%", "Year-on-year growth in FDE demand, globally.", "Indeed, April 2026"),
    ("+150%", "Year-on-year growth in demand for AI-governance skills.", "LinkedIn, 2026"),
    ("60%", "of the Fortune 118 will have appointed a head of AI governance by end-2026.",
     "Forrester"),
]

PATH_FACTS = [
    ("AG", "8 modules · 25 lessons · ≈60 hours · any discipline · no technical background required"),
    ("BUNDLE", "AG + FDE · ≈180 hours. FDE unlocks after AG completion and is available only here"),
    ("FDE", "5 modules · 12 units · 36 lessons · ≈120 hours · little or no programming · one project "
            "carried through five stages"),
]

METHOD = ["Purpose", "Authority", "Evidence", "Consequence"]

LEAVE_WITH_COMMON = [
    ("Take a use case apart", "What it is for, who authorises it, what evidence would prove it worked, "
                              "and what happens when it fails."),
    ("Prioritise risk proportionately", "Not a checklist. A judgement about which risks matter at which "
                                        "consequence level, and why."),
    ("Build an approach an institution can adopt", "One that survives contact with a regulator, an "
                                                   "auditor or a board — because the reasoning is written down."),
    ("Defend the limits", "Say what the system cannot do, and where a human must decide. The part most "
                          "AI courses leave out."),
]

LEAVE_WITH_FDE = ("Ship with coding agents", "From no programming to a working build: frame it, ship it, "
                                             "test it, and explain the adoption to the people who have to live with it.")

VARIANTS = {
    "individual": {
        "label": "For individual learners",
        "cover_sub": "Two programmes, one path. Start with the governance mindset on your own — or take "
                     "the whole path to FDE practice.",
        "tenure_label": "Individual · 2–3 hours a day",
        "tenure_value": "≈6 months",
        "priced": True,
        "who": "For people who will have to answer for how AI is used — analysts, managers, consultants, "
               "teachers, and engineers moving into the role.",
        "where_h2": "Where you learn it",
        "where_lead": "On Quintuple Academy's own platform — live today, with real learners on it.",
        "programme_h2": "Two programmes. One path.",
        "closing_h2": "Start where it fits",
        "closing": "If the programme is wrong for you, you will be told so in the first conversation.",
    },
    "college-government": {
        "label": "For government colleges",
        "cover_sub": "A cohort programme in AI governance and practice, scheduled around your academic "
                     "calendar and assessed by human assessors.",
        "tenure_label": "College cohort · 1–2 hours a day",
        "tenure_value": "≈9 months",
        "priced": False,
        "who": "For institutions that must show how AI is governed before they permit it — and for the "
               "students who will be asked to operate it.",
        "where_h2": "Where your cohort learns",
        "where_lead": "On Quintuple Academy's own platform — live today, and the same environment your "
                      "faculty can inspect.",
        "programme_h2": "What the cohort studies",
        "closing_h2": "Ask for a cohort briefing",
        "closing": "Institutional cohorts are quoted per deployment — pricing follows cohort size and "
                   "programme scope.",
    },
    "college-private": {
        "label": "For private colleges",
        "cover_sub": "A cohort programme that gives your students the governance mindset employers are "
                     "hiring for, and your faculty a defensible position in an AI-first classroom.",
        "tenure_label": "College cohort · 1–2 hours a day",
        "tenure_value": "≈9 months",
        "priced": False,
        "who": "For institutions competing on placement outcomes — and for faculty who need a position "
               "on AI that holds up in front of a classroom.",
        "where_h2": "Where your cohort learns",
        "where_lead": "On Quintuple Academy's own platform — live today, and the same environment your "
                      "faculty can inspect before a single student enrols.",
        "programme_h2": "What the cohort studies",
        "closing_h2": "Ask for a cohort briefing",
        "closing": "Institutional cohorts are quoted per deployment — pricing follows cohort size and "
                   "programme scope.",
    },
    "organisation": {
        "label": "For organisations",
        "cover_sub": "Bench training for the role your teams will need: AI governance discipline, and the "
                     "engineering practice that ships it safely.",
        "tenure_label": "Organisation bench · intensive",
        "tenure_value": "≈2–3 months",
        "priced": False,
        "who": "For teams that already run AI pilots and need people who can govern them — and deliver "
               "the next one properly.",
        "where_h2": "Where your bench learns",
        "where_lead": "On Quintuple Academy's platform, scheduled intensively around your delivery "
                      "calendar.",
        "programme_h2": "What your bench studies",
        "closing_h2": "Scope a bench programme",
        "closing": "Bench programmes are quoted per deployment — scope follows team size, starting level "
                   "and the environment you run.",
    },
}

SECTION_TITLES = ["What this is", "Where you learn", "The programme", "How it works",
                  "Market demand", "What you leave with", "Schedule", "Assessment",
                  "Fees", "Limits"]
N_SECTIONS = len(SECTION_TITLES)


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
        c.drawRightString(W - MR, 20 * mm, "quintt.co.in   ·   EDITION 1.1   ·   FY27")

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
        c.setFillColor(HAIR)
        c.rect(ML, 18 * mm, CW, 0.5, stroke=0, fill=1)
        c.setFillColor(META)
        c.setFont("Inter", 7.2)
        c.drawString(ML, 13 * mm, "quintt.co.in   ·   info@quintt.co.in")
        c.setFont("Mono", 7.2)
        n = doc.page - 1
        c.drawRightString(W - MR, 13 * mm, "%02d / %02d" % (n, N_SECTIONS))


def hair(space=10, colour=HAIR):
    t = Table([[""]], colWidths=[CW], rowHeights=[0.1])
    t.setStyle(TableStyle([("LINEABOVE", (0, 0), (-1, 0), 0.6, colour),
                           ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), space)]))
    return t


def fact_rows(rows, key_w=30 * mm):
    data = [[Paragraph(k, S["h3"]), Paragraph(v, S["body-tight"])] for k, v in rows]
    t = Table(data, colWidths=[key_w, CW - key_w])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("TOPPADDING", (0, 0), (-1, -1), 10),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
                           ("LEFTPADDING", (0, 0), (0, -1), 0),
                           ("LINEBELOW", (0, 0), (-1, -2), 0.4, HAIR)]))
    return t


def numbered(rows, num_w=11 * mm):
    """Numbered rules with mono numerals — the brochure's counting device."""
    data = []
    for i, (head, text) in enumerate(rows, start=1):
        data.append([Paragraph("%02d" % i, S["num-sm"]),
                     Paragraph("<b>%s</b><br/>%s" % (head, text), S["body-tight"])])
    t = Table(data, colWidths=[num_w, CW - num_w])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("TOPPADDING", (0, 0), (-1, -1), 8),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                           ("LEFTPADDING", (0, 0), (0, -1), 0),
                           ("LINEBELOW", (0, 0), (-1, -2), 0.4, HAIR)]))
    return t


def stat_grid():
    cells = []
    for big, cap, src in STATS:
        cells.append([Paragraph(big, S["num"]),
                      Paragraph(cap, S["body-tight"]),
                      Paragraph(src, S["small"])])
    left = Table([[c] for c in cells[:2]], colWidths=[(CW - 8 * mm) / 2])
    right = Table([[c] for c in cells[2:]], colWidths=[(CW - 8 * mm) / 2])
    t = Table([[left, right]], colWidths=[(CW - 8 * mm) / 2, (CW - 8 * mm) / 2])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (0, 0), 8 * mm),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    for tbl in (left, right):
        tbl.setStyle(TableStyle([("TOPPADDING", (0, 0), (-1, -1), 0),
                                 ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                 ("BOTTOMPADDING", (0, 0), (-1, -1), 10)]))
    return t


def method_band():
    cells = [Paragraph(w, S["big"]) for w in METHOD]
    t = Table([cells], colWidths=[CW / 4.0] * 4)
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 6),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                           ("LINEBELOW", (0, -1), (-1, -1), 1.4, MATCHA)]))
    return t


def price_block():
    rows = [("AG — standalone", "₹10,000"),
            ("AG + FDE bundle — launch", "₹17,500"),
            ("Was", "₹25,000"),
            ("You save", "₹7,500   (30%)")]
    data = [[Paragraph(a, S["body-tight"]), Paragraph(b, S["num-sm"])] for a, b in rows]
    t = Table(data, colWidths=[CW - 45 * mm, 45 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
                           ("TOPPADDING", (0, 0), (-1, -1), 10),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
                           ("RIGHTPADDING", (1, 0), (1, -1), 0),
                           ("ALIGN", (1, 0), (1, -1), "RIGHT"),
                           ("LINEBELOW", (0, 0), (-1, -2), 0.4, HAIR),
                           ("TEXTCOLOR", (1, 2), (1, 3), META)]))
    return t


# ---- pages ---------------------------------------------------------------
def page_cover(v):
    inside = "     ".join("%02d  %s" % (i + 1, s) for i, s in enumerate(SECTION_TITLES))
    return [
        Spacer(1, 62 * mm),
        Paragraph('<font color="#95CA41"><b>ACADEMY PROGRAMME</b></font>', S["kicker"]),
        Spacer(1, 2 * mm),
        Paragraph('<font color="#F7E9D7">From foundation<br/>to FDE practice.</font>',
                  ParagraphStyle("c1", fontName="Serif", fontSize=42, leading=45, textColor=RICE)),
        Spacer(1, 10 * mm),
        Paragraph('<font color="#E8D3BB">%s</font>' % v["cover_sub"],
                  ParagraphStyle("c2", fontName="Inter", fontSize=12, leading=19, textColor=HAIR)),
        Spacer(1, 11 * mm),
        Paragraph('<font color="#95CA41">%s</font>' % v["label"].upper(),
                  ParagraphStyle("c3", fontName="Inter-Sb", fontSize=8, leading=11, textColor=MATCHA)),
        Spacer(1, 88 * mm),
        Paragraph('<font color="#C9AFA6">%s</font>' % inside,
                  ParagraphStyle("c4", fontName="Mono", fontSize=6.9, leading=10, textColor=HAIR)),
    ]


def page_what(v):
    return [Paragraph("01 — What this is", S["kicker"]),
            Paragraph("A governance mindset, and<br/>the practice that follows it.", S["h2"]),
            Paragraph("Quintuple Academy teaches how AI is governed before it is used — who authorises "
                      "a system, what evidence proves it worked, and where a human must decide. The "
                      "engineering role follows from that discipline, not the other way round.", S["body"]),
            Spacer(1, 5 * mm),
            hair(9),
            Paragraph("Who this is for", S["kicker"]),
            Paragraph(v["who"], S["body"]),
            Spacer(1, 4 * mm),
            Paragraph("Out of scope", S["kicker"]),
            Paragraph("No-code chatbot wrappers and consumer prompt tools. If the output has to survive "
                      "an audit or an institutional sign-off, it is in scope — otherwise it is not "
                      "what this teaches.", S["body"]),
            Spacer(1, 5 * mm),
            Paragraph("Quintuple Academy is the education arm of Quintuple Technology, which builds "
                      "governance-first AI infrastructure. The programme teaches the discipline the "
                      "company practices.", S["small"])]


def page_where(v):
    return [Paragraph("02 — Where you learn", S["kicker"]),
            Paragraph(v["where_h2"], S["h2"]),
            Paragraph(v["where_lead"], S["lead"]),
            numbered([
                ("AI tutors, identified as AI", "The tutor you learn with is a model, and it says so. "
                                                "It is never presented as a person."),
                ("Human assessors decide", "Every assessment that produces a credential is decided by a "
                                           "person. No model certifies anyone."),
                ("Assessor escalation, built in", "When the work needs a human judgement, it escalates to "
                                                  "one — as a routine part of the platform, not an "
                                                  "exception."),
                ("Lessons, practice and assessment in one place", "The work you do is the work you are "
                                                                  "assessed on. There is no separate "
                                                                  "exam to cram for."),
                ("Governance-first by design", "The platform runs under the same discipline the "
                                               "programme teaches: purpose, authority, evidence, "
                                               "consequence. You learn the method inside a system that "
                                               "follows it."),
            ]),
            Spacer(1, 7 * mm),
            Paragraph("“The thing you are learning is the thing you are using.”", S["quote"]),
            Paragraph("If the platform could not explain its own decisions, teaching governance inside "
                      "it would be a contradiction. It can, which is the point.", S["small"])]


def page_programme(v):
    story = [Paragraph("03 — The programme", S["kicker"]),
             Paragraph(v["programme_h2"], S["h2"]),
             Paragraph("AG installs the governance mindset. FDE is the engineering practice that follows "
                       "it — available only inside the bundle, after AG completion.", S["body"]),
             Spacer(1, 5 * mm),
             Paragraph("AG · The foundation", S["h3"]),
             Paragraph("The governance mindset", S["h2-sm"]),
             fact_rows([("Structure", "8 modules · 25 lessons"),
                        ("Hours", "≈60 hours"),
                        ("Background", "Any discipline — no technical background required"),
                        ("Price", "₹10,000 standalone, excluding GST" if v["priced"]
                         else "Included in the cohort quotation")]),
             Spacer(1, 8 * mm),
             Paragraph("FDE · The role", S["h3"]),
             Paragraph("The engineering practice", S["h2-sm"]),
             fact_rows([("Structure", "5 modules · 12 units · 36 lessons"),
                        ("Hours", "≈120 hours — one project carried through five stages"),
                        ("Access", "Unlocks after AG completion · bundle only"),
                        ("Programming", "Little or none to start — you work with coding agents"),
                        ("Total", "AG + FDE ≈180 hours")])]
    return story


def page_method(v):
    return [Paragraph("04 — How it works", S["kicker"]),
            Paragraph("Four questions, asked of every system.", S["h2"]),
            Paragraph("The method is not a framework to memorise. It is four questions asked in order, "
                      "and the work does not move on until each has an answer on the record.", S["body"]),
            Spacer(1, 6 * mm),
            method_band(),
            Spacer(1, 7 * mm),
            numbered([
                ("Purpose", "What is this system for, and what is it explicitly not for?"),
                ("Authority", "Who is allowed to approve it, and at which level of consequence?"),
                ("Evidence", "What would prove it worked — and who could reproduce that proof?"),
                ("Consequence", "What happens when it fails, and who is accountable when it does?"),
            ]),
            Spacer(1, 6 * mm),
            Paragraph("FDE carries one project through five stages using the same four questions. You "
                      "leave with a build and the reasoning behind it, not a certificate of attendance.",
                      S["small"])]


def page_demand(v):
    return [Paragraph("05 — Market demand", S["kicker"]),
            Paragraph("The demand is for people who can govern,<br/>not just operate.", S["h2"]),
            Paragraph("Two roles are growing at once: the governance role that decides what AI is "
                      "permitted to do, and the engineering role that ships it. The programme is built "
                      "for both, in that order.", S["body"]),
            Spacer(1, 6 * mm),
            stat_grid(),
            Spacer(1, 8 * mm),
            hair(9),
            Paragraph("Two roles, one path", S["kicker"]),
            fact_rows([
                ("AG → governance",
                 "Deciding what an AI system may do, at which consequence level, with what evidence, "
                 "and where a human must approve. Titles vary: AI governance lead, risk and assurance, "
                 "programme owner."),
                ("AG + FDE → engineering",
                 "Embedding with an institution and taking AI from demo to running system: frame it, "
                 "ship it, test it, explain the adoption. Palantir, OpenAI, Anthropic, Google and "
                 "Databricks all hire this role — as Forward Deployed Engineer."),
            ]),
            Spacer(1, 4 * mm),
            Paragraph("Figures describe market demand and are cited to their source. They are not a "
                      "promise of employment, a salary expectation, or a forecast for any individual "
                      "learner.", S["small"])]


def page_leave(v):
    rows = list(LEAVE_WITH_COMMON)
    if not v["priced"]:
        rows = rows[:3]
    else:
        rows.append(LEAVE_WITH_FDE)
    story = [Paragraph("06 — What you leave with", S["kicker"]),
             Paragraph("Six months of work, and<br/>something you can show for it.", S["h2"]),
             numbered(rows),
             Spacer(1, 6 * mm),
             hair(9),
             Paragraph("The credential", S["h3"]),
             Spacer(1, 2 * mm),
             Paragraph("A qualification attests that you demonstrated the programme's defined "
                       "capabilities, decided by human assessors. It is not a guarantee of employment, "
                       "and this brochure promises no placement outcome.", S["body"]),
             Spacer(1, 3 * mm),
             Paragraph("What we will not claim: that completing the programme makes you ready for a "
                       "specific role, at a specific employer, at a specific salary. What it does is "
                       "give you work you can show, and the reasoning to defend it.", S["small"])]
    return story


def page_schedule(v):
    own = v["label"].split()[-1].rstrip("s")
    rows = [("Individual · 2–3 hrs a day", "≈6 months", "Individual"),
            ("College cohort · 1–2 hrs a day", "≈9 months", "College"),
            ("Organisation bench · intensive", "≈2–3 months", "Organisation")]
    marked = []
    for label, value, who in rows:
        mark = ' <font color="#95CA41">●</font>' if who.lower().startswith(own.lower()[:6]) else ""
        marked.append((label, value + mark))
    return [Paragraph("07 — Schedule", S["kicker"]),
            Paragraph("How long it actually takes", S["h2"]),
            Paragraph("The same ≈180 hours takes a different number of months depending on how much of "
                      "a day you can give it. This is the schedule for your situation.", S["body"]),
            Spacer(1, 5 * mm),
            fact_rows([("Total", "≈180 hours — AG ≈60 + FDE ≈120"),
                       ("Validity", "AG 6 months · bundle 1 year — the entitlement window, measured as "
                                    "time to complete"),
                       ("Your schedule", v["tenure_value"] + " at " + v["tenure_label"].split("· ")[-1])]),
            Spacer(1, 8 * mm),
            hair(9),
            Paragraph("Why the same programme takes different lengths", S["kicker"]),
            Paragraph("The hours do not change. The daily hours do.", S["body"]),
            fact_rows(marked),
            Spacer(1, 5 * mm),
            Paragraph("A schedule is not an outcome — the hours and months describe how long the "
                      "programme takes to complete, not what a learner will be doing afterwards.",
                      S["small"])]


def page_assessment(v):
    return [Paragraph("08 — Assessment", S["kicker"]),
            Paragraph("Credential from assessment,<br/>not attendance.", S["h2"]),
            Paragraph("Human assessors decide assessments. AI does not certify anyone.", S["lead"]),
            Paragraph("You are assessed on work you can show and defend — the reasoning behind a "
                      "decision, the evidence you would produce if challenged, and the limits you can "
                      "name. Completing the hours does not by itself produce a credential; "
                      "demonstrating the capability does.", S["body"]),
            Spacer(1, 6 * mm),
            hair(9),
            Paragraph("What an assessor is looking for", S["kicker"]),
            fact_rows([("The reasoning", "Can you explain why this approach, and not another?"),
                       ("The evidence", "What would prove it worked — and could someone else reproduce it?"),
                       ("The limits", "What does this system refuse to do, and where does a human step in?"),
                       ("The record", "Would this survive an audit six months from now?")]),
            Spacer(1, 7 * mm),
            Paragraph("“An answer without a source does not ship.”", S["quote"]),
            Paragraph("The discipline the programme teaches, applied to the programme itself.", S["small"])]


def page_commercial(v):
    story = [Paragraph("09 — " + ("Fees" if v["priced"] else "Commercial"), S["kicker"]),
             Paragraph("Fees" if v["priced"] else v["closing_h2"], S["h2"])]
    if v["priced"]:
        story += [price_block(), Spacer(1, 5 * mm),
                  Paragraph("All prices exclude GST. The launch bundle price is a current offer, not a "
                            "permanent list price.", S["small"]),
                  Spacer(1, 4 * mm),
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
                             ("Schedule", v["tenure_value"] + " at " + v["tenure_label"].split("· ")[-1]),
                             ("Faculty", "FQP by selection — ask about the faculty lane"),
                             ("Assessment", "Human assessors; AI does not certify")]),
                  Spacer(1, 5 * mm),
                  Paragraph("No price is published for institutional cohorts because scope drives it: "
                            "cohort size, starting level and the environment you run decide the shape "
                            "of the programme.", S["small"]),
                  Spacer(1, 5 * mm), hair(9),
                  Paragraph("Faculty Qualification Programme", S["h3"]),
                  Spacer(1, 2 * mm),
                  Paragraph("FQP runs alongside a cohort for teaching staff: training to lead in an "
                            "AI-first classroom, work with AI tutors, and hold the judgement only a "
                            "teacher holds. By selection, not by purchase.", S["body"])]
    return story


def page_limits(v):
    return [Paragraph("10 — Limits", S["kicker"]),
            Paragraph("What we cannot show you yet.", S["h2"]),
            Paragraph("Cohort outcomes are not published yet — we would rather show you none than show "
                      "you a number we cannot stand behind.", S["body"]),
            Paragraph("This is education, not employment. A completed programme demonstrates "
                      "capability; it does not place anyone in a job.", S["body"]),
            Paragraph("Enrolment figures, completion rates and placement outcomes will be published when "
                      "they exist in a form we can defend. Until then, the absence is the honest answer.",
                      S["body"]),
            Spacer(1, 6 * mm), hair(9),
            Paragraph("Talk to a person", S["h3"]),
            Spacer(1, 2 * mm),
            Image(MARK, width=13 * mm, height=12.8 * mm, mask="auto"),
            Spacer(1, 3 * mm),
            Paragraph("info@quintt.co.in", S["body-tight"]),
            Spacer(1, 5 * mm), hair(9),
            Paragraph("Where to go next", S["kicker"]),
            fact_rows([("Enrol", "quintt.co.in/academy/programme"),
                       ("Institutional cohorts", "Quoted per deployment — ask for a briefing"),
                       ("Questions", "info@quintt.co.in — answered, or the claim withdrawn")]),
            Spacer(1, 5 * mm),
            Paragraph("Every claim in this brochure is a claim we can produce evidence for. If one is "
                      "unclear, ask, and it will be answered or withdrawn.", S["small"])]


def build(key, v):
    path = os.path.join(OUT, "quintuple-academy-%s-v1.1.pdf" % key)
    doc = Brochure(path, v, title="Quintuple Academy - %s" % v["label"],
                   author="Quintuple Technology", subject="Academy Programme brochure")
    story = page_cover(v) + [NextPageTemplate("content"), PageBreak()]
    pages = [page_what(v), page_where(v), page_programme(v), page_method(v), page_demand(v),
             page_leave(v), page_schedule(v), page_assessment(v), page_commercial(v), page_limits(v)]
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
