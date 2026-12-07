from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
import sys
OUT = sys.argv[1]
RED = colors.HexColor("#e2231a"); CASE = colors.HexColor("#1b1c1e"); LINE = colors.HexColor("#d9d5cc")
ss = getSampleStyleSheet()
H1 = ParagraphStyle("h1", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=26, leading=30, alignment=0, spaceAfter=6)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=15, textColor=RED, spaceBefore=12, spaceAfter=4)
B = ParagraphStyle("b", parent=ss["BodyText"], fontName="Helvetica", fontSize=11, leading=15, spaceAfter=5)
S = ParagraphStyle("s", parent=B, fontSize=9, leading=12, textColor=colors.HexColor("#555"))

def deco(c, d):
    c.saveState(); c.setFillColor(CASE); c.rect(0, letter[1]-0.55*inch, letter[0], 0.55*inch, fill=1, stroke=0)
    c.setFillColor(RED); c.rect(0, letter[1]-0.6*inch, letter[0], 0.05*inch, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 14); c.drawString(0.6*inch, letter[1]-0.37*inch, "GRAWL")
    c.setFont("Helvetica", 9); c.drawRightString(letter[0]-0.6*inch, letter[1]-0.37*inch, "Grip & Rig Arm Wrestling League")
    c.setFillColor(colors.HexColor("#777")); c.drawString(0.6*inch, 0.45*inch, d.title); c.drawRightString(letter[0]-0.6*inch, 0.45*inch, f"Page {c.getPageNumber()}")
    c.restoreState()

def build(name, title, story):
    doc = SimpleDocTemplate(f"{OUT}/{name}", pagesize=letter, leftMargin=0.7*inch, rightMargin=0.7*inch, topMargin=0.95*inch, bottomMargin=0.8*inch, title=title, author="GRAWL")
    doc.build(story, onFirstPage=deco, onLaterPages=deco)

def tbl(rows, widths=None, head=True):
    t = Table(rows, colWidths=widths, repeatRows=1 if head else 0)
    st = [("FONT", (0,0), (-1,-1), "Helvetica", 9.5), ("GRID", (0,0), (-1,-1), 0.5, LINE), ("VALIGN", (0,0), (-1,-1), "TOP"),
          ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5)]
    if head: st += [("BACKGROUND", (0,0), (-1,0), CASE), ("TEXTCOLOR", (0,0), (-1,0), colors.white), ("FONT", (0,0), (-1,0), "Helvetica-Bold", 9.5)]
    t.setStyle(TableStyle(st)); return t
P = lambda t, s=B: Paragraph(t, s)
def sect(h, items): return [P(h, H2)] + [P(f"{i+1}. {x}") for i, x in enumerate(items)]

# 1 Rulebook
r = [P("Official Rulebook", H1), P("Version 1.0 · Founding season. Chapter refs may adapt minor points for open nights; sanctioned events follow this book as written.", S)]
r += sect("1 · The table", ["Stand-up table: top surface 40 in (101.6 cm) from the floor; tabletop 36 × 26 in; stable with no wobble under full load.", "Elbow pads 7 × 7 × 2 in, square-edged, 2 in from each puller's edge, overlapping by half toward the pulling-arm side.", "Touch (pin) pads 10 in long × 4 in high, padded, angled, on each puller's off-hand side.", "Hand pegs 1 in diameter × 6 in high, one at each end on the centre line.", "Centre line peg to peg. Tables must meet the GRAWL fabrication spec (GRAWL-T1) or WAF spec before ranked use."])
r += sect("2 · Setup & grip", ["At least one foot on the floor at all times.", "Elbow stays in contact with its pad until the match ends.", "Shoulders start square and above the tabletop.", "Palms together, thumbs wrapped, both pullers' thumb knuckles visible. Wrists straight at the set.", "Off hand holds the peg for the whole match.", "No agreed grip in about 60 seconds: the referee sets a referee's grip."])
r += sect("3 · The start", ["Referee checks elbows, shoulders, wrists and centring.", "Command: \"Ready… GO!\" The referee releases on GO.", "Force before GO is a false start and a foul; the grip is reset."])
r += sect("4 · Winning", ["Pin: any part of the opponent's wrist or hand touches the pin pad or breaks the plane of its top.", "Two fouls lose the match. A pin caused by a foul is not a pin.", "Deliberately releasing the grip with the hand past centre toward your own side loses.", "Unable to continue: loss by forfeit."])
r += [P("5 · Fouls (two = loss)", H2), tbl([["Foul", "What it looks like"], ["False start", "Moving before GO"], ["Elbow off pad", "Elbow loses contact with its pad"], ["Off hand off peg", "Letting go or grabbing anything else"], ["Shoulder below table", "Dropping the shoulder under the tabletop"], ["Body into the arms", "Touching hands/arms with head, shoulder or body"], ["Intentional slip", "Opening the grip to escape"], ["Unsportsmanlike", "Ignoring the ref, deliberate danger, taunting after warning"], ["Both feet off floor", "At least one foot must stay down"]], [2*inch, 4.9*inch])]
r += sect("6 · Straps", ["Grip breaks without a foul: reset in a referee's grip.", "After a second slip, or whenever the ref judges fair, the pair is strapped until the match ends.", "A deliberate slip is a foul, then strap."])
r += sect("7 · Safety stops", ["The referee stops the match at once for a dangerous position — above all the break-arm position (body turned away, eyes off the hand, arm driven behind the shoulder line).", "First time: warning and restart from a referee's grip. Second time in the match: foul.", "No pulling with an injury, under the influence, or without a signed waiver."])
r += sect("8 · Weigh-in & equipment", ["Weigh-in on the day, calibrated scale, street clothes, no shoes.", "No rings, watches, bracelets or sleeves past the elbow on the pulling arm.", "Elbow sleeves allowed; wrist wraps not during the pull.", "Chalk only by mutual agreement; no lotions or oils."])
r += sect("9 · Referees", ["Sanctioned matches need a certified head referee; state level and up add a side referee.", "On-table calls are final, subject to protest."])
r += sect("10 · Conduct", ["Shake hands before and after. Trash talk is fine; personal attacks on identity, family or job are not.", "Visibly intoxicated pullers do not pull.", "Performance-enhancing drugs are banned at state level and up.", "Harassment of anyone means removal from the league."])
r += sect("11 · Protests", ["Puller or team captain only, within 5 minutes, to the head referee or event director.", "Video review at state level and up when available.", "The event director's decision is final for that event."])
r += [Spacer(1, 10), P("GRAWL rules are league rules built on common arm wrestling practice. Other federations' rules differ in details.", S)]
build("GRAWL-Rulebook.pdf", "GRAWL Official Rulebook", r)

# 2 Program
w = [P("8-Week Starter Program", H1), P("For novices. Two table sessions and two strength sessions per week. Warm up 10–15 minutes before every session. Stop at any sharp pain, pop, numbness or tingling. General training information, not medical advice.", S)]
weeks = [("Weeks 1–2 · Foundations", [["Grip + set-up reps with partner", "5 × 5 at 30%", "Table"], ["Wrist curls", "3 × 20", "Strength"], ["Reverse curls", "3 × 15", "Strength"], ["Band pronation", "3 × 20 each", "Strength"], ["Band cupping", "3 × 20 each", "Strength"], ["Safety position walkthrough", "Every session", "Table"]]),
("Weeks 3–4 · Connective tissue", [["Hammer curls", "3 × 20–30 light", "Strength"], ["Rising (loading pin or band)", "3 × 20", "Strength"], ["Side-pressure band pulls", "4 × 15", "Strength"], ["Position holds, no GO", "6 × 5–10 s", "Table"], ["Tendon pump (very light curls)", "1 × 50+", "Recovery"]]),
("Weeks 5–6 · Positions", [["Static hook hold at 60%", "6 × 10 s", "Table"], ["Static toproll hold at 60%", "6 × 10 s", "Table"], ["Back-pressure rows", "4 × 10", "Strength"], ["Cupping curls (thick handle)", "4 × 12", "Strength"], ["Start timing with ref caller", "10 clean starts", "Table"]]),
("Week 7 · Live pulls", [["Refereed practice pulls at 80%", "4–6 pulls, 3+ min rest", "Table"], ["Table pulls (cable/band)", "4 × 8", "Strength"], ["Shoulder Y-T-W", "2 × 10 each", "Recovery"]]),
("Week 8 · Deload + first meetup", [["All strength work", "Half volume", "Strength"], ["Light technical table work", "15 minutes", "Table"], ["Weigh in, sign waiver, pull in Novice", "Chapter night", "Event"]])]
for h, rows in weeks:
    w += [KeepTogether([P(h, H2), tbl([["Exercise", "Sets × reps / time", "Type"]] + rows, [3.6*inch, 2*inch, 1.3*inch])])]
w += [P("Progression rule", H2), P("Add weight only when every set feels smooth with clean form and the arm feels 4/5 or better the next day. Tendons and elbows adapt slower than muscle — when in doubt, keep the load and add reps."), P("Log every session in the GRAWL training log (website Tools page or the printable sheet).", S)]
build("GRAWL-8-Week-Starter-Program.pdf", "GRAWL 8-Week Starter Program", w)

# 3 Ref card
c = [P("Referee Pocket Card", H1)]
card = [["SET-UP CHECK", "Elbows on pads · shoulders square, above table · wrists straight · thumb knuckles visible · off hands on pegs · hands centred"],
["COMMAND", "\"Ready… GO!\" — release on GO"], ["PIN", "Wrist or hand touches pin pad or breaks its top plane"],
["FOULS (2 = loss)", "False start · elbow off pad · off hand off peg · shoulder below table · body into arms · intentional slip · both feet off floor · unsportsmanlike"],
["SLIP", "1st: referee's grip · 2nd: STRAP · deliberate: foul + strap"],
["SAFETY STOP", "Break-arm position (body turned away, eyes off hand, arm behind shoulder): STOP NOW. 1st warning · 2nd foul"],
["NO PULL IF", "Injured · intoxicated · no waiver · jewellery on pulling arm"],
["PROTEST", "Puller/captain only · within 5 min · to head ref or event director"]]
CB=ParagraphStyle("cb",parent=B,fontSize=11,leading=14,spaceAfter=0); card=[[P("<b>"+a+"</b>",ParagraphStyle("cr",parent=CB,textColor=RED)),P(b,CB)] for a,b in card]
t = Table(card, colWidths=[1.6*inch, 5.3*inch]); t.setStyle(TableStyle([("FONT", (0,0), (0,-1), "Helvetica-Bold", 11), ("FONT", (1,0), (1,-1), "Helvetica", 11), ("TEXTCOLOR", (0,0), (0,-1), RED), ("GRID", (0,0), (-1,-1), 0.8, CASE), ("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("TOPPADDING", (0,0), (-1,-1), 9), ("BOTTOMPADDING", (0,0), (-1,-1), 9)]))
c += [t, Spacer(1, 14), P("Print at 100%, cut along the border, fold in half. Full rules: Official Rulebook.", S)]
build("GRAWL-Referee-Card.pdf", "GRAWL Referee Pocket Card", c)

# 4 Host kit
h = [P("Chapter Host Kit", H1), P("Everything a captain needs to run a chapter night.", S)]
h += [P("Gear list", H2), tbl([["Item", "Qty", "Notes"], ["Competition table", "1–2", "Built to GRAWL-T1 fabrication spec (WAF dimensions)"], ["Calibrated scale", "1", "Check against a known weight before each night"], ["Grip straps", "2", "Padded, quick-release"], ["Printed waivers + pens", "40+", "Attorney-reviewed version"], ["Bracket sheets / tablet", "1 per class", "Or use the website Bracket builder"], ["Referee shirts / lanyards", "2", "Ref must be identifiable"], ["First aid kit + ice packs", "1", "Know the nearest urgent care / ER"], ["Chalk", "1 bag", "Only by mutual agreement"], ["Speaker / mic", "Optional", "For the callout segment"]], [2.4*inch, 1*inch, 3.5*inch])]
h += [P("Night run-sheet", H2), tbl([["Time", "Block"], ["T-60", "Set table, test stability, set scale, safety briefing for refs"], ["T-30", "Doors · waivers · weigh-in · class assignments"], ["T-0", "Welcome + 3-minute safety talk (eyes on hand, shoulder behind hand)"], ["+10", "Novice brackets, right arm then left"], ["+60", "Amateur / Pro brackets by class"], ["+120", "Callout segment: booked challenges, best of 3 or supermatches"], ["+150", "Results, points, photos, next date announced"], ["After", "Send results to the league office for rankings"]], [1*inch, 5.9*inch])]
h += [P("Captain checklist", H2)] + [P("[  ]  " + x) for x in ["Venue confirmed and OK with arm wrestling", "At least one certified referee booked", "Waivers printed and reviewed by an attorney", "RSVP list pulled from the website", "Event posted on the Events page and shared to the group chat", "Results and photos submitted within 48 hours"]]
h += [PageBreak(), P("Bracket sheet · 8 pullers", H1), P("Class: ____________  Arm: R / L   Date: __________   Ref: __________", B), Spacer(1, 8)]
br = [["Round 1", "", "Semis", "", "Final", "Champion"]]
for i in range(8): br.append([f"Seed {[1,8,4,5,2,7,3,6][i]}: ____________", "", "____________" if i % 2 == 0 else "", "", "____________" if i % 4 == 0 else "", "____________" if i == 0 else ""])
t = Table(br, colWidths=[1.9*inch, .2*inch, 1.6*inch, .2*inch, 1.5*inch, 1.5*inch], rowHeights=[22]+[34]*8); t.setStyle(TableStyle([("FONT", (0,0), (-1,-1), "Helvetica", 10), ("FONT", (0,0), (-1,0), "Helvetica-Bold", 10), ("LINEBELOW", (0,0), (-1,0), 1, CASE)]))
h += [t]
build("GRAWL-Chapter-Host-Kit.pdf", "GRAWL Chapter Host Kit", h)

# 5 Waiver
wv = [P("Participant Waiver — TEMPLATE", H1), P("<b>This is a starting template, not legal advice.</b> Have a Florida-licensed attorney review and adapt it before use. Waiver enforceability varies by state, and minors require separate parental consent language.", S)]
for hd, tx in [("Assumption of risk", "I understand that arm wrestling involves physical exertion and risk of injury, including but not limited to muscle and tendon strains and tears, elbow and shoulder injuries, dislocations, and fractures of the arm, including spiral fractures of the humerus. I voluntarily choose to participate and accept these risks."),
("Health", "I confirm I am at least 18 years old, in good health, have no injury or medical condition that makes participation unsafe, and am not under the influence of alcohol or drugs. I will stop and tell a referee if I feel pain or injury."),
("Rules and referees", "I agree to follow the GRAWL rulebook and the instructions of referees and event staff, including safety stops."),
("Release", "To the fullest extent permitted by law, I release and agree not to sue [LEAGUE ENTITY NAME], its organizers, referees, volunteers, sponsors and the venue for injury or loss arising from my participation, except where caused by gross negligence or intentional misconduct."),
("Media", "I consent to being photographed and filmed at events and to GRAWL using that media to promote the league."),
("Medical treatment", "I authorize event staff to seek emergency medical care for me if needed, at my own expense.")]:
    wv += [P(hd, H2), P(tx)]
wv += [Spacer(1, 18)] + [P(x + " ______________________________________", B) for x in ["Participant name:", "Signature:", "Date:", "Emergency contact name & phone:"]]
build("GRAWL-Waiver-Template.pdf", "GRAWL Participant Waiver Template", wv)

# 6 Training log
lg = [P("12-Week Training Log", H1), P("Name: ____________________   Class: __________   Main style: __________   Goal event: ______________", B), Spacer(1, 6)]
rows = [["Wk", "Date", "Type", "Main work (sets × reps × load)", "Min", "Arm 1–5", "Notes"]] + [[str(i//2+1) if i % 2 == 0 else "", "", "", "", "", "", ""] for i in range(24)]
t = Table(rows, colWidths=[.35*inch, .7*inch, .9*inch, 2.5*inch, .45*inch, .6*inch, 1.4*inch], rowHeights=[20]+[24]*24, repeatRows=1)
t.setStyle(TableStyle([("FONT",(0,0),(-1,-1),"Helvetica",9),("GRID",(0,0),(-1,-1),.5,LINE),("BACKGROUND",(0,0),(-1,0),CASE),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONT",(0,0),(-1,0),"Helvetica-Bold",9)]))
lg += [t]
build("GRAWL-Training-Log.pdf", "GRAWL Training Log", lg)
print("ok")
