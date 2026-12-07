"""GRAWL Referee Handbook (PDF)."""
import sys
from reportlab.lib.pagesizes import letter, landscape
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak, NextPageTemplate, KeepTogether)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

OUT = sys.argv[1]
RED = colors.HexColor("#e2231a"); CASE = colors.HexColor("#1b1c1e"); LINE = colors.HexColor("#c9c5bc"); TINT = colors.HexColor("#f4f2ed")
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=26, leading=30, spaceAfter=6)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=15, leading=18, textColor=RED, spaceBefore=12, spaceAfter=5)
B = ParagraphStyle("b", fontName="Helvetica", fontSize=11, leading=15, spaceAfter=5)
S = ParagraphStyle("s", parent=B, fontSize=9, leading=12, textColor=colors.HexColor("#555"))
SAY = ParagraphStyle("say", parent=B, fontName="Helvetica-Bold", backColor=TINT, borderPadding=(6, 8, 6, 8), spaceBefore=6, spaceAfter=10, leftIndent=8, rightIndent=8)
C = ParagraphStyle("c", parent=B, fontSize=9.5, leading=12, spaceAfter=0)
CB = ParagraphStyle("cb", parent=C, fontName="Helvetica-Bold", textColor=colors.white)
P = lambda t, s=B: Paragraph(t, s)

def chrome(c, d):
    w, h = c._pagesize
    c.saveState()
    c.setFillColor(CASE); c.rect(0, h - .55*inch, w, .55*inch, fill=1, stroke=0)
    c.setFillColor(RED); c.rect(0, h - .6*inch, w, .05*inch, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 14); c.drawString(.6*inch, h - .37*inch, "GRAWL")
    c.setFont("Helvetica", 9); c.drawRightString(w - .6*inch, h - .37*inch, "Referee Handbook · v1.0")
    c.setFillColor(colors.HexColor("#777")); c.drawString(.6*inch, .45*inch, "Grip & Rig Arm Wrestling League"); c.drawRightString(w - .6*inch, .45*inch, f"Page {c.getPageNumber()}")
    c.restoreState()

def tbl(rows, widths, head=True, h=None):
    data = [[Paragraph(str(x), CB if (head and i == 0) else C) for x in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0, rowHeights=h)
    st = [("GRID", (0,0), (-1,-1), .6, LINE), ("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]
    if head: st += [("BACKGROUND", (0,0), (-1,0), CASE), ("TEXTCOLOR", (0,0), (-1,0), colors.white)]
    t.setStyle(TableStyle(st))
    if head:
        for i in range(len(rows[0])): pass
    return t

doc = BaseDocTemplate(f"{OUT}/GRAWL-Referee-Handbook.pdf", pagesize=letter, title="GRAWL Referee Handbook", author="GRAWL")
doc.addPageTemplates([PageTemplate("p", [Frame(.7*inch, .8*inch, letter[0] - 1.4*inch, letter[1] - 1.75*inch)], onPage=chrome, pagesize=letter),
                      PageTemplate("l", [Frame(.6*inch, .8*inch, letter[1] - 1.2*inch, letter[0] - 1.75*inch)], onPage=chrome, pagesize=landscape(letter))])
st = []
st += [P("Referee Handbook", H1),
       P("Every pull on a GRAWL table has a referee. You keep it <b>fair</b>, you keep it <b>safe</b>, and you keep it <b>moving</b> — in that order. This handbook covers the eight Referee Academy lessons, the certification levels, and two sheets to print: the hands-on sign-off (Appendix A) and the table scoresheet (Appendix B)."),
       P("Path to Level 1: read the lessons → pass the online rules quiz (20 of 25) → ref 10 matches with a captain or Level 2 ref watching → a captain certifies you in the console and you go on the roster.", S)]

lessons = [
 ("1 · The ref's job", ["You own the table from weigh-in until the pin. Nobody touches the table, the pullers or the straps without you.",
  "Stand at the end of the table, centred on the grip, eyes level with the hands. At state level and up a side ref stands at the other end and watches elbows and shoulders.",
  "<i>Common mistake:</i> watching the crowd or the bracket sheet during a pull. Eyes on the hands, every second."], None),
 ("2 · Before the match", ["Check every puller: signed waiver, right class and arm, no rings, watches or bracelets, no sleeves past the elbow on the pulling arm, no lotion. Elbow sleeves are fine; wrist wraps come off. Chalk only if both agree.",
  "Anyone visibly intoxicated or nursing an injury doesn't pull. No arguing, no exceptions."], "\"Waiver? Rings off. Sleeves up. Let's go.\""),
 ("3 · Setting the grip", ["Elbows on the pads. Off hands on the pegs. Shoulders square and above the table. Palms together, thumbs wrapped, both pullers' thumb knuckles visible. Wrists straight. Hands centred over the centre line.",
  "Give them about a minute to agree. If they can't, set a <b>referee's grip</b>: you place the hands, they don't adjust.",
  "<i>Common mistake:</i> letting a puller pre-load the grip toward his side. Not centred? Reset."], "\"Thumbs. Square up. Wrists straight. Hold.\""),
 ("4 · The start", ["Hold the grip lightly. When both are set and still, call <b>\"Ready… GO!\"</b> and release on GO. Vary the pause after Ready so nobody can guess it.",
  "Any force before GO is a false start: a foul. Stop, call it, reset."], "\"Ready… GO!\""),
 ("5 · Fouls (two = loss)", ["False start · elbow off the pad · off hand off the peg · shoulder below the tabletop · head, shoulder or body touching the arms · intentional slip · both feet off the floor · unsportsmanlike conduct after a warning.",
  "Call each one loud and clear, point at the puller, stop, reset. A pin that happens because of a foul isn't a pin — call the foul."], "\"Foul — elbow, red side. That's one.\""),
 ("6 · Slips and straps", ["Grip comes apart with no foul: reset in a referee's grip. Second slip, or whenever you judge it fair: strap them until the match ends.",
  "A deliberate slip is a foul, then the strap. A puller who lets go on purpose with his hand past centre toward his own side loses."], "\"Second slip. Strap.\""),
 ("7 · The safety stop", ["The most important call you make. Watch for the <b>break-arm position</b>: body turned away, eyes off his own hand, arm driven back behind the shoulder line. That's how upper-arm fractures happen.",
  "<b>Stop immediately</b> — hands in, loud STOP. First time: warning, restart in a referee's grip. Second time in the same match: foul.",
  "Also stop for any pop, crack, scream, or a puller who stops resisting. When in doubt, stop."], "\"STOP! Eyes on your hand. Warning.\""),
 ("8 · Pins, results and protests", ["Pin: any part of the wrist or hand touches the pin pad or breaks the plane of its top. Call it, raise the winner's arm, make sure the result is recorded.",
  "Protests: puller or team captain only, within 5 minutes, to the head ref or event director. Listen, decide, move on. Video review at state level and up.",
  "Bar crowd control: nobody at the table but pullers and refs. Tape line clear. If the crowd gets rowdy, pause the bracket until it settles."], "\"Pin! Winner, blue.\"")]
for title, paras, say in lessons:
    block = [P(title, H2)] + [P(x) for x in paras]
    if say: block.append(P(say, SAY))
    st.append(KeepTogether(block))

st += [KeepTogether([P("Certification levels", H2),
       tbl([["Level", "Can do", "Requirements"],
            ["1 · Chapter Ref", "Run matches at chapter nights", "Lessons + quiz (20/25) + 10 supervised matches"],
            ["2 · Head Ref", "Run a full bracket, rule on protests, supervise Level 1 sign-offs", "50 matches as Level 1, a state-event assist, captain's recommendation"],
            ["3 · Official", "Regional, national and World Pull events", "2 years as Level 2, evaluated at a state event, yearly recertification"]],
           [1.3*inch, 2.6*inch, 3.2*inch]),
       P("Every level re-takes the rules quiz once a year and after any rulebook update.", S)]),
       P("Quick calls", H2),
       tbl([["Situation", "Call"],
            ["Force before GO", "Foul (false start), reset"],
            ["Elbow off pad / off hand off peg / shoulder below table", "Foul"],
            ["First clean slip", "Referee's grip"],
            ["Second slip", "Strap"],
            ["Deliberate slip", "Foul + strap"],
            ["Break-arm position", "STOP. 1st warning, 2nd foul"],
            ["Two fouls", "Match lost"],
            ["Pin caused by a foul", "Not a pin — call the foul"],
            ["No waiver / intoxicated / injured", "Doesn't pull"]], [4.3*inch, 2.8*inch])]

# Appendix A
st += [PageBreak(), P("Appendix A · Hands-on sign-off", H1),
       P("Candidate: ______________________________   Quiz code: ________________   Chapter: ____________", B),
       P("Ref 10 matches with a captain or Level 2 ref watching. Tick each skill at least once across the 10 matches.", S)]
skills = ["Checked waiver, class, jewellery and sleeves", "Set a clean grip — thumbs visible, wrists straight, centred", "Clean \"Ready… GO!\" with varied pause",
          "Called a false start", "Called an elbow or peg foul", "Set a referee's grip", "Strapped a pair after a second slip",
          "Made a safety stop (or a drill of one)", "Called a pin and raised the winner", "Recorded the result correctly", "Kept the crowd behind the tape line"]
st += [tbl([["Skill", "Done", "Supervisor initials"]] + [[s, "", ""] for s in skills], [4.9*inch, .5*inch, 1.7*inch], h=[20] + [21]*len(skills)), Spacer(1, 8)]
st += [tbl([["#", "Date", "Event", "Class · arm", "Pullers", "Calls made", "Sup."]] + [[str(i+1), "", "", "", "", "", ""] for i in range(10)],
           [.35*inch, .75*inch, 1.3*inch, 1.0*inch, 1.6*inch, 1.5*inch, .6*inch], h=[20] + [21]*10), Spacer(1, 10),
       P("Certified Level 1 by: ______________________________   Date: ____________   Entered in captain console: [  ]", B)]

# Appendix B — scoresheet (landscape)
st += [NextPageTemplate("l"), PageBreak(), P("Appendix B · Table scoresheet", H1),
       P("Event: ______________________   Date: ___________   Class: ______________   Arm:  R  /  L   Head ref: ______________", B)]
hdr = ["#", "Red puller", "Blue puller", "Red fouls", "Blue fouls", "Strap", "Safety stops", "Winner", "Ref"]
st += [tbl([hdr] + [[str(i+1), "", "", "[  ]  [  ]", "[  ]  [  ]", "Y / N", "", "R / B", ""] for i in range(14)],
           [.35*inch, 2.0*inch, 2.0*inch, .85*inch, .85*inch, .65*inch, 1.0*inch, .75*inch, .6*inch], h=[20] + [26]*14),
       P("Two ticked foul boxes = loss. Enter every result in the captain console before you leave.", S)]
doc.build(st)
print("ok")
