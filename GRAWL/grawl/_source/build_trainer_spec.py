"""GRAWL-T2 Launch Trainer — fabrication spec + training protocols (PDF)."""
import math, sys
from reportlab.lib.pagesizes import letter, landscape
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak, NextPageTemplate, KeepTogether)
from reportlab.graphics.shapes import Drawing, Rect, Line, String, Circle, Polygon, Group, Wedge
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

OUT = sys.argv[1]
RED = colors.HexColor("#e2231a"); CASE = colors.HexColor("#1b1c1e"); STEEL = colors.HexColor("#8a9099")
LINE = colors.HexColor("#c9c5bc"); DIM = colors.HexColor("#1d4ed8"); PLY = colors.HexColor("#e9dcc3")
DK = colors.HexColor("#3a3d41"); MID = colors.HexColor("#6b7076"); LT = colors.HexColor("#c8ccd0"); BAND = colors.HexColor("#16a34a")
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=24, leading=28, spaceAfter=4)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=14, leading=17, textColor=RED, spaceBefore=10, spaceAfter=5)
B = ParagraphStyle("b", fontName="Helvetica", fontSize=10, leading=13.5, spaceAfter=4)
S = ParagraphStyle("s", parent=B, fontSize=8.5, leading=11, textColor=colors.HexColor("#555"))
C = ParagraphStyle("c", parent=B, fontSize=9, leading=11.5, spaceAfter=0)
CB = ParagraphStyle("cb", parent=C, fontName="Helvetica-Bold")
P = lambda t, s=B: Paragraph(t, s)
REV = "Rev A · Dec 2026"

def chrome(c, d):
    w, h = c._pagesize
    c.saveState()
    c.setFillColor(CASE); c.rect(0, h - 0.5*inch, w, 0.5*inch, fill=1, stroke=0)
    c.setFillColor(RED); c.rect(0, h - 0.54*inch, w, 0.04*inch, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 13); c.drawString(0.5*inch, h - 0.33*inch, "GRAWL")
    c.setFont("Helvetica", 8.5); c.drawString(1.25*inch, h - 0.33*inch, "Launch Trainer — Fabrication Spec & Program")
    c.drawRightString(w - 0.5*inch, h - 0.33*inch, f"Dwg GRAWL-T2 · {REV}")
    c.setFillColor(colors.HexColor("#555")); c.setFont("Helvetica", 7.5)
    c.drawString(0.5*inch, 0.32*inch, "INCHES UNLESS NOTED · DO NOT SCALE · BREAK ALL EDGES · Tol: pivot/stop holes ±1/32, frame ±1/16")
    c.drawRightString(w - 0.5*inch, 0.32*inch, f"Sheet {c.getPageNumber()}")
    c.restoreState()

def lab(g, x, y, t, fs=7.5, col=CASE, a="start", b=False):
    g.add(String(x, y, t, fontName="Helvetica-Bold" if b else "Helvetica", fontSize=fs, fillColor=col, textAnchor=a))
def dim_h(g, x1, x2, y, t):
    g.add(Line(x1, y, x2, y, strokeColor=DIM, strokeWidth=0.6))
    for x in (x1, x2): g.add(Line(x, y-3, x, y+3, strokeColor=DIM, strokeWidth=0.6))
    lab(g, (x1+x2)/2, y+2.5, t, 7.5, DIM, "middle")
def dim_v(g, x, y1, y2, t, left=True):
    g.add(Line(x, y1, x, y2, strokeColor=DIM, strokeWidth=0.6))
    for y in (y1, y2): g.add(Line(x-3, y, x+3, y, strokeColor=DIM, strokeWidth=0.6))
    lab(g, x-4 if left else x+4, (y1+y2)/2-2.5, t, 7.5, DIM, "end" if left else "start")
def lead(g, x1, y1, x2, y2, t, a="start"):
    g.add(Line(x1, y1, x2, y2, strokeColor=CASE, strokeWidth=0.5)); g.add(Circle(x1, y1, 1.3, fillColor=CASE, strokeColor=None))
    lab(g, x2 + (3 if a == "start" else -3), y2 - 2.5, t, 7.3, CASE, a)
def poly_rect(cx, cy, L, W, ang):
    ux, uy = math.cos(ang), math.sin(ang); vx, vy = -uy, ux; pts = []
    for a, b in ((-W/2, 0), (W/2, 0), (W/2, L), (-W/2, L)):
        pts += [cx + a*vx*0 + a*math.cos(ang - math.pi/2)*0 + (a*(-uy)*0), 0]
    return pts

# ---------- geometry (front elevation, viewed from trainee A, right-arm setup) ----------
# X = table X (inches); Z = height above floor. Pivot sits on opponent (B) elbow pad centre: X=16.25.
PX, PZ = 16.25, 43.0          # pivot: 3" above the 40" table surface
LEV = 12.0                    # pivot to handle centre
EYES = (4, 8, 12)
MASTX = 41.0                  # pulley mast centre (5" past the table end)
def lever_pt(r, deg):          # deg: 0 = vertical, +ve = toward trainee's pin pad (-X)
    a = math.radians(deg); return PX - r*math.sin(a), PZ + r*math.cos(a)

def front_elev(sc=11.0):
    x0, x1, z0, z1 = -2, 46, 31, 63
    ox, oz = 40, 26
    W = (x1 - x0)*sc + ox + 30; H = (z1 - z0)*sc + oz + 20
    d = Drawing(W, H); g = Group(); d.add(g)
    X = lambda x: ox + (x - x0)*sc; Z = lambda z: oz + (z - z0)*sc
    # table (broken below)
    g.add(Rect(X(0), Z(37), 36*sc, 2*sc, fillColor=DK, strokeColor=CASE))
    g.add(Rect(X(0), Z(39), 36*sc, 0.75*sc, fillColor=PLY, strokeColor=CASE)); g.add(Rect(X(0), Z(39.75), 36*sc, 0.25*sc, fillColor=colors.black))
    for lx in (0, 34): g.add(Rect(X(lx), Z(32), 2*sc, 5*sc, fillColor=DK, strokeColor=CASE))
    g.add(Line(X(-1), Z(32), X(37), Z(32), strokeColor=CASE, strokeDashArray=[6, 3])); lab(g, X(18), Z(31.2) - 4, "table legs and base not shown (see GRAWL-T1)", 7, MID, "middle")
    # A's elbow pad + peg for reference
    for px in (1, 35): g.add(Rect(X(px - .5), Z(40), sc, 6*sc, fillColor=LT, strokeColor=CASE))
    # ghost positions (behind the plate)
    for deg in (30, 60, 90):
        ex, ez = lever_pt(LEV, deg); g.add(Line(X(PX), Z(PZ), X(ex), Z(ez), strokeColor=STEEL, strokeWidth=5, strokeDashArray=[3, 3]))
    # base plate, cheeks, stop plate
    g.add(Rect(X(11.25), Z(40), 10*sc, 0.25*sc, fillColor=MID, strokeColor=CASE))
    g.add(Rect(X(PX - 2.5), Z(40.25), 5*sc, 4.25*sc, fillColor=MID, strokeColor=CASE))           # cheek (front one visible)
    g.add(Wedge(X(PX), Z(PZ), 5.5*sc, 70, 185, fillColor=colors.HexColor("#9aa0a6"), strokeColor=CASE))  # stop/lock plate arc
    for deg in (-15, 0, 15, 30, 45, 60, 75, 90):
        hx, hz = lever_pt(4.75, deg); g.add(Circle(X(hx), Z(hz), 0.25*sc, fillColor=colors.white, strokeColor=CASE))
        tx, tz = lever_pt(6.4, deg); lab(g, X(tx), Z(tz) - 3, f"{deg}°", 6.5, CASE, "middle")
    # lever vertical
    g.add(Rect(X(PX - 0.75), Z(PZ), 1.5*sc, (LEV + 1)*sc, fillColor=RED, strokeColor=CASE))
    g.add(Circle(X(PX), Z(PZ), 0.8*sc, fillColor=LT, strokeColor=CASE))
    # handle socket + head
    g.add(Rect(X(PX - 0.9), Z(PZ + LEV - 1.5), 1.8*sc, 3*sc, fillColor=DK, strokeColor=CASE))
    g.add(Rect(X(PX - 0.62), Z(PZ + LEV + 1.5), 1.25*sc, 4.5*sc, fillColor=colors.HexColor("#111"), strokeColor=CASE))
    # eyes on +X face
    for r in EYES:
        g.add(Circle(X(PX + 1.05), Z(PZ + r), 0.32*sc, fillColor=colors.white, strokeColor=CASE, strokeWidth=1.2))
    # outrigger + mast + pulley
    g.add(Rect(X(21.25), Z(40), (MASTX + 1 - 21.25)*sc, 2*sc, fillColor=DK, strokeColor=CASE))
    g.add(Rect(X(MASTX - 1), Z(40), 2*sc, 18*sc, fillColor=DK, strokeColor=CASE))
    for r in EYES:
        g.add(Circle(X(MASTX), Z(PZ + r), 0.28*sc, fillColor=colors.white, strokeColor=CASE))   # pulley clevis holes
        g.add(Rect(X(MASTX - 1 - 3), Z(PZ + r - 1.6) , 3*sc, 0.9*sc, fillColor=BAND, strokeColor=CASE))  # band pegs (below holes)
    g.add(Circle(X(MASTX + 1.75), Z(PZ + 8), 1.75*sc, fillColor=LT, strokeColor=CASE))           # sheave at 8" setting
    # cable
    g.add(Line(X(PX + 1.05), Z(PZ + 8), X(MASTX + 1.75), Z(PZ + 8 + 1.75), strokeColor=colors.HexColor("#b45309"), strokeWidth=1.6))
    g.add(Line(X(MASTX + 3.5), Z(PZ + 8), X(MASTX + 3.5), Z(31), strokeColor=colors.HexColor("#b45309"), strokeWidth=1.6))
    lab(g, X(MASTX + 4.2), Z(33), "to loading pin", 7, CASE)
    # scale inline
    g.add(Rect(X(26), Z(PZ + 7.3), 3*sc, 1.6*sc, fillColor=colors.HexColor("#fde68a"), strokeColor=CASE)); lab(g, X(27.5), Z(PZ + 7.75), "SCALE", 6.5, CASE, "middle", True)
    # dims & callouts
    dim_v(g, X(PX + 3.4), Z(40), Z(PZ), '3"', left=False)
    dim_v(g, X(PX + 2.6), Z(PZ), Z(PZ + LEV), '12" pivot → handle', left=False)
    lead(g, X(PX + 1.05), Z(PZ + 4), X(PX + 5.5), Z(PZ + 1.6), 'cable eyes 4 / 8 / 12"')
    lead(g, X(MASTX - 2.5), Z(PZ + 12 - 1.2), X(MASTX - 6), Z(PZ + 15.5), "band pegs (x3)", "end")
    lead(g, X(MASTX + 1.75), Z(PZ + 9.75), X(MASTX + 1), Z(PZ + 14.6), '3-1/2" sheave, moves to 4/8/12" hole')
    sx, sz = lever_pt(5.2, 82); lead(g, X(sx), Z(sz), X(1.5), Z(52), "stop / lock plate", "end")
    lead(g, X(PX), Z(PZ + LEV + 4), X(PX - 5), Z(PZ + LEV + 6.2), "swap-out handle head", "end")
    lab(g, X(-1.5), Z(58.5), "travel: toward trainee's pin pad", 7.5, RED, "start", True)
    g.add(Line(X(4), Z(57.2), X(-1), Z(57.2), strokeColor=RED, strokeWidth=1.4)); g.add(Polygon([X(-1.6), Z(57.2), X(-0.6), Z(57.7), X(-0.6), Z(56.7)], fillColor=RED, strokeColor=RED))
    return d

def plan(sc=8.6):
    ox, oy = 40, 56; W = 48*sc + ox + 20; H = 30*sc + oy + 20
    d = Drawing(W, H); g = Group(); d.add(g)
    X = lambda x: ox + x*sc; Y = lambda y: oy + y*sc
    g.add(Rect(X(0), Y(0), 36*sc, 26*sc, fillColor=colors.HexColor("#2a2c2f"), strokeColor=CASE, strokeWidth=1.2))
    for (x0, y0, w, h) in [(0, 0, 36, 2), (0, 24, 36, 2), (2, 9, 32, 2), (2, 15, 32, 2)]:
        g.add(Rect(X(x0), Y(y0), w*sc, h*sc, fillColor=None, strokeColor=STEEL, strokeDashArray=[3, 2], strokeWidth=0.5))
    g.add(Line(X(1), Y(13), X(35), Y(13), strokeColor=colors.HexColor("#ffb02e"), strokeWidth=2))
    g.add(Rect(X(16.25), Y(2), 7*sc, 7*sc, fillColor=RED, strokeColor=colors.white))
    lab(g, X(19.75), Y(5.2), "PAD A", 7, colors.white, "middle", True)
    for px in (1, 35): g.add(Circle(X(px), Y(13), .5*sc, fillColor=LT, strokeColor=colors.white))
    # base plate where pad B was
    g.add(Rect(X(11.25), Y(14.5), 10*sc, 11.5*sc, fillColor=MID, strokeColor=colors.white))
    for bx in (12.25, 20.25):
        for by in (16, 25): g.add(Circle(X(bx), Y(by), .35*sc, fillColor=colors.white, strokeColor=CASE))
    g.add(Rect(X(PX - 2.5), Y(19.0), 5*sc, 3*sc, fillColor=DK, strokeColor=colors.white))     # cheeks + lever (plan)
    g.add(Rect(X(PX - .75), Y(19.75), 1.5*sc, 1.5*sc, fillColor=RED, strokeColor=colors.white))
    # outrigger + mast
    g.add(Rect(X(21.25), Y(19.5), (MASTX + 1 - 21.25)*sc, 2*sc, fillColor=DK, strokeColor=colors.white))
    g.add(Rect(X(MASTX - 1), Y(19.5), 2*sc, 2*sc, fillColor=colors.black, strokeColor=colors.white))
    g.add(Rect(X(34), Y(18.5), 2*sc, 4*sc, fillColor=None, strokeColor=colors.HexColor("#ffb02e"), strokeWidth=1.2))
    lab(g, X(16.25), Y(23.2), "LEVER", 7, colors.white, "middle", True)
    lab(g, X(28), Y(22.2), "OUTRIGGER 2x2", 7, colors.white, "middle", True)
    lab(g, X(16.25), Y(15.3), "BASE PLATE 1/4\"", 7, colors.white, "middle", True)
    lead(g, X(35), Y(22.5), X(39.5), Y(25.5), "U-bolt clamp to end rail")
    lead(g, X(20.25), Y(25), X(22.5), Y(28.6), '4 × 3/8" through-bolts into T1 rails')
    lead(g, X(MASTX), Y(20.5), X(44), Y(15), "mast + pulley")
    dim_h(g, X(0), X(36), Y(-2.5), '36" table')
    dim_h(g, X(36), X(MASTX), Y(-2.5), '5"')
    dim_v(g, X(-1.5), Y(13), Y(20.5), '7-1/2"')
    lab(g, X(18), Y(-5.2), "PULLER A (TRAINEE)", 7.5, CASE, "middle", True)
    lab(g, X(0), Y(28.3), "PULLER B SIDE — TRAINER REPLACES PAD B", 7.5, CASE, "start", True)
    return d

def det_pivot():
    s = 13; d = Drawing(250, 160); g = Group(); d.add(g); ox, oy = 30, 30
    g.add(Rect(ox, oy, 8*s, .25*s, fillColor=MID, strokeColor=CASE))                 # base plate
    for cx in (1.5, 6.25):
        g.add(Rect(ox + cx*s, oy + .25*s, .25*s, 4.5*s, fillColor=MID, strokeColor=CASE))   # cheeks 1/4"
    g.add(Rect(ox + 2.25*s, oy + 2.4*s, 3.5*s, 1.6*s, fillColor=RED, strokeColor=CASE))      # lever hub tube
    g.add(Rect(ox + 2.25*s, oy + 2.55*s, .4*s, 1.3*s, fillColor=colors.HexColor("#d97706"), strokeColor=CASE))
    g.add(Rect(ox + 5.35*s, oy + 2.55*s, .4*s, 1.3*s, fillColor=colors.HexColor("#d97706"), strokeColor=CASE))
    g.add(Rect(ox + .6*s, oy + 3.0*s, 7.4*s, .5*s, fillColor=LT, strokeColor=CASE))           # axle
    g.add(Rect(ox + 8*s - 6, oy + 2.85*s, 8, .8*s, fillColor=CASE)); g.add(Rect(ox + .2*s, oy + 2.8*s, .4*s, .9*s, fillColor=CASE))
    lead(g, ox + 4*s, oy + 3.25*s, ox + 4*s, oy + 6.2*s, '1" grade-8 bolt axle, nyloc')
    lead(g, ox + 2.45*s, oy + 2.6*s, ox + 1*s, oy + 1.4*s, "bronze flange bushings", "end")
    lead(g, ox + 6.35*s, oy + 4.4*s, ox + 8.6*s, oy + 5.4*s, '1/4" cheeks')
    lead(g, ox + 4*s, oy + 2.4*s, ox + 8.6*s, oy + 1.6*s, '1-1/2" OD hub tube')
    dim_h(g, ox + 1.75*s, ox + 6.25*s, oy - 12, '4-1/2" between cheeks')
    lab(g, 4, 150, "DETAIL A · PIVOT SECTION", 8, CASE, b=True)
    return d

def det_stop():
    s = 11; d = Drawing(240, 160); g = Group(); d.add(g); cx, cy = 120, 46
    g.add(Wedge(cx, cy, 6*s, 70, 185, fillColor=colors.HexColor("#c4c8cc"), strokeColor=CASE))
    g.add(Rect(cx - .75*s, cy, 1.5*s, 7*s, fillColor=RED, strokeColor=CASE))
    g.add(Circle(cx, cy, .6*s, fillColor=LT, strokeColor=CASE))
    for deg in (-15, 0, 15, 30, 45, 60, 75, 90):
        a = math.radians(deg); hx, hy = cx - 4.75*s*math.sin(a), cy + 4.75*s*math.cos(a)
        g.add(Circle(hx, hy, .26*s, fillColor=colors.white, strokeColor=CASE))
        tx, ty = cx - 6.7*s*math.sin(a), cy + 6.7*s*math.cos(a); lab(g, tx, ty - 3, f"{deg}°", 6.5, CASE, "middle")
    lead(g, cx, cy + 4.75*s, cx + 2.8*s, cy + 6.2*s, 'lock-pin hole in lever @ 4-3/4"')
    lab(g, 6, 18, '1/4" plate, 6" radius. 1/2" holes on 4-3/4" radius every 15°.', 7, CASE)
    lab(g, 6, 8, "STOP pin (rubber sleeve) limits travel · LOCK pin through lever = isometric", 7, CASE)
    lab(g, 6, 150, "DETAIL B · STOP / LOCK PLATE (on rear cheek)", 8, CASE, b=True)
    return d

def det_heads():
    s = 9; d = Drawing(500, 130); g = Group(); d.add(g)
    heads = [("H1 FIXED", '1-1/4" x 5" knurled'), ("H2 SPIN", '1-1/4" on bearings'), ("H3 THICK", '2" dia for cupping'), ("H4 OFFSET", "2\" offset, 7 angles"), ("H5 STRAP", '2" webbing loop')]
    for i, (n, t) in enumerate(heads):
        x = 20 + i*96; y = 22
        g.add(Rect(x + 22, y, 12, 26, fillColor=DK, strokeColor=CASE))                 # 1" stub
        if n == "H1 FIXED": g.add(Rect(x + 17, y + 26, 22, 45, fillColor=colors.HexColor("#111"), strokeColor=CASE))
        if n == "H2 SPIN":
            g.add(Rect(x + 17, y + 26, 22, 45, fillColor=colors.HexColor("#444"), strokeColor=CASE))
            for k in range(5): g.add(Line(x + 17, y + 30 + k*9, x + 39, y + 34 + k*9, strokeColor=LT))
        if n == "H3 THICK": g.add(Rect(x + 10, y + 26, 36, 45, fillColor=colors.HexColor("#111"), strokeColor=CASE))
        if n == "H4 OFFSET":
            g.add(Rect(x + 22, y + 26, 30, 8, fillColor=DK, strokeColor=CASE)); g.add(Rect(x + 44, y + 34, 18, 40, fillColor=colors.HexColor("#111"), strokeColor=CASE))
        if n == "H5 STRAP":
            g.add(Rect(x + 20, y + 26, 16, 6, fillColor=DK, strokeColor=CASE))
            g.add(Polygon([x + 14, y + 32, x + 42, y + 32, x + 48, y + 72, x + 8, y + 72], fillColor=None, strokeColor=colors.HexColor("#b91c1c"), strokeWidth=3))
        lab(g, x + 28, y - 10, n, 7.5, CASE, "middle", True); lab(g, x + 28, y - 19, t, 6.8, CASE, "middle")
    lab(g, 4, 120, 'DETAIL C · HANDLE HEADS — all on a 1" stub that drops into the lever socket, locked with a 1/4" detent pin', 8, CASE, b=True)
    return d

def tbl(rows, widths, head=True):
    data = [[Paragraph(str(c), CB if (head and i == 0) else C) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    st = [("GRID", (0,0), (-1,-1), .5, LINE), ("VALIGN", (0,0), (-1,-1), "TOP"), ("TOPPADDING", (0,0), (-1,-1), 3.5), ("BOTTOMPADDING", (0,0), (-1,-1), 3.5)]
    if head: st.append(("BACKGROUND", (0,0), (-1,0), colors.HexColor("#ecebe7")))
    t.setStyle(TableStyle(st)); return t

doc = BaseDocTemplate(f"{OUT}/GRAWL-Launch-Trainer-Spec.pdf", pagesize=letter, title="GRAWL Launch Trainer — Spec & Program", author="GRAWL")
doc.addPageTemplates([PageTemplate("port", [Frame(.5*inch, .55*inch, letter[0] - inch, letter[1] - 1.2*inch)], onPage=chrome, pagesize=letter),
                      PageTemplate("land", [Frame(.5*inch, .55*inch, letter[1] - inch, letter[0] - 1.2*inch)], onPage=chrome, pagesize=landscape(letter))])
st = []
# Sheet 1
st += [P("Launch Trainer — GRAWL-T2", H1),
       P("A bolt-on training lever for the GRAWL-T1 competition table. It replaces the opponent's elbow pad and pivots exactly where an opponent's elbow would be, so the handle travels the same arc a real hand does — from the start position down to <i>your</i> pin pad. Load it with plates on a cable, bands, or both. An inline peak-hold scale shows the pounds you put out, so progress is a number, not a feeling.", B)]
st += [P("What it trains", H2)] + [P(x) for x in [
    "<b>The launch:</b> explosive starts from a dead stop on a GO call — fast-twitch, rate of force development, the first 0–30° where most matches are won.",
    "<b>Position strength:</b> chain the lever at 0°, 15°, 30°, 45°… through the scale and pull max isometrics; peak pounds at each angle become your scoreboard.",
    "<b>Overload:</b> heavy cable loads, heavy negatives and accommodating band tension that gets harder the further you drive.",
    "<b>Grip/wrist styles:</b> swap handle heads for side pressure, rising, cupping (hook), pronation (toproll) and strap work."]]
key = [["Feature", "Spec"],
       ["Mount", "Bolts onto GRAWL-T1 in place of elbow pad B · 4 × 3/8\" through-bolts into the top-frame rails"],
       ["Pivot", 'At pad B centre, 3" above table surface · 1" grade-8 axle in bronze bushings'],
       ["Lever", '1-1/2" × 1-1/2" × 3/16" wall square tube · 12" pivot-to-handle · cable eyes at 4, 8 and 12"'],
       ["Travel", "-15° (behind start) to 90° (pin) · stop and lock holes every 15°"],
       ["Resistance", 'Cable over a 3-1/2" sheave to a plate loading pin (max 200 lb on the pin) and/or bands on 3 mast pegs'],
       ["Leverage", 'Cable at 12" eye = 1:1 at the handle · 8" ≈ 2/3 · 4" ≈ 1/3 (light, fast work)'],
       ["Readout", "Inline digital crane scale, peak hold, ≥ 300 kg / 660 lb. For tests, chain the 12\" eye straight to the mast through the scale — the chain length sets the angle and the reading ≈ force at the handle"],
       ["Heads", "H1 fixed · H2 free-spinning · H3 2\" thick · H4 offset (pronation / supination) · H5 strap loop"],
       ["Arms", "Right or left: mount on the matching T1 hole set, outrigger and mast flip to the other end"]]
st += [P("Key specs", H2), tbl(key, [1.2*inch, 6.3*inch])]
st += [P("Sheets: 1 Summary · 2 Front elevation · 3 Plan on table · 4 Details · 5 Cut list & hardware · 6 Build, test & safety · 7 Training program", S)]
st += [NextPageTemplate("land"), PageBreak()]
# Sheet 2
st += [P("Sheet 2 · Front elevation — viewed from the trainee (Puller A), right-arm setup", H2), front_elev(10.2)]
st += [P("The lever is drawn at the start position (0°, vertical). Dashed ghosts show 30°, 60° and 90°. Resistance always pulls the lever back toward the start, so the trainee works exactly like driving an opponent's hand to the pin pad.", S)]
st += [PageBreak()]
# Sheet 3
st += [P("Sheet 3 · Plan view on the T1 table (right-arm setup)", H2), plan(8.6)]
mount = [["T1 rail", "Right-arm holes (X)", "Left-arm holes (X)", "Y"],
         ["Stiffener rail (Y 15–17)", "12.25 and 20.25", "15.75 and 23.75", "16"],
         ["Long rail, B side (Y 24–26)", "12.25 and 20.25", "15.75 and 23.75", "25"]]
st += [tbl(mount, [2.2*inch, 2.2*inch, 2.2*inch, 0.8*inch]),
       P('Drill 13/32" through the vinyl, ply and <b>both walls</b> of each rail; weld or press in 3/8" ID crush tubes so the tube can\'t collapse. Unused holes take flush black caps. <b>Add these 8 holes to every T1 build</b> — it makes any table trainer-ready.', S)]
st += [NextPageTemplate("port"), PageBreak()]
# Sheet 4
st += [P("Sheet 4 · Details", H2)]
dt = Table([[det_pivot(), det_stop()]], colWidths=[3.75*inch, 3.75*inch]); st += [dt, Spacer(1, 6), det_heads()]
st += [P("Pivot", H2), P('Lever hub: 1-1/2" OD × 3/16" wall tube, 4" long, welded across the bottom of the lever. Press a 1" ID × 1-1/4" OD bronze flange bushing into each end. Axle: 1" × 6" grade-8 hex bolt through both cheeks and the hub, with a 1" nyloc and hardened washers. Shim washers so there is no side play. Grease the bushings.', C),
       P("Stop / lock plate", H2), P('1/4" plate, 6" radius quarter-disc, welded to the rear cheek concentric with the axle. 1/2" holes on a 4-3/4" radius at -15°, 0°, 15°, 30°, 45°, 60°, 75° and 90° (0° = vertical). Matching 1/2" hole through the lever at 4-3/4" from the pivot. <b>Stop pins</b> (1/2" × 3" with rubber sleeves) go in the plate only and limit travel. <b>Lock pin</b> (1/2" quick-release with lanyard, rated ≥ 4,000 lb double shear) goes through the plate and lever for isometric <i>training</i> holds. The lock pin carries the load, so the scale reads nothing — for <i>tests</i> use the test chain instead (Sheet 7, Block 1).', C),
       P("Handle socket and heads", H2), P('Weld a 1-1/4" OD × 1" ID × 3" sleeve to the top of the lever. Each head has a 1" × 3" stub with a 1/4" cross-hole; H4 stub has 7 cross-holes so the offset handle can be set at 0°, ±20°, ±40°, ±60° — tilting it toward pronation trains the toproll, toward supination trains the hook. Handles: knurled or with tennis-grip wrap; H2 spins on two 1" ID sealed bearings.', C)]
st += [PageBreak()]
# Sheet 5
cut = [["Mark", "Part", "Material", "Qty", "Size", "Notes"],
       ["T2-1", "Base plate", '1/4" plate', "1", '10" × 11-1/2"', "4 × 13/32\" holes per Sheet 3"],
       ["T2-2", "Cheeks", '1/4" plate', "2", '5" × 4-1/2" tall', '1-1/32" axle hole, 3" above base top'],
       ["T2-3", "Stop/lock plate", '1/4" plate', "1", '6" R quarter disc', "8 × 1/2\" holes on 4-3/4\" R"],
       ["T2-4", "Lever", '1-1/2" sq × 3/16" tube', "1", '14"', "Lock hole @ 4-3/4\""],
       ["T2-5", "Hub", '1-1/2" OD × 3/16" tube', "1", '4"', "Bushings each end"],
       ["T2-6", "Handle socket", '1-1/4" OD × 1" ID DOM', "1", '3"', '1/4" detent cross-hole'],
       ["T2-7", "Cable eyes", '3/8" plate tabs', "3", '1-1/2" × 2"', '1/2" hole, at 4/8/12"'],
       ["T2-8", "Outrigger", '2×2×11ga tube', "1", '21"', "Welded to base plate edge with gussets"],
       ["T2-9", "Mast", '2×2×11ga tube', "1", '18"', '1/2" clevis holes at 4/8/12" above pivot height'],
       ["T2-10", "Band pegs", '1" round bar', "3", '3"', "On the lever side of the mast, just below each hole"],
       ["T2-11", "Pulley clevis", '1/4" plate', "2", '2" × 4"', "Carries the sheave on a 1/2\" bolt"],
       ["T2-12", "Gussets", '1/4" plate', "4", '3" triangles', "Outrigger-to-base, mast-to-outrigger"]]
st += [P("Sheet 5 · Cut list", H2), tbl(cut, [.55*inch, 1.15*inch, 1.6*inch, .4*inch, 1.25*inch, 2.55*inch])]
hw = [["Hardware", "Qty", "Notes"],
      ['1" × 6" grade-8 hex bolt, nyloc, hardened washers', "1 set", "Axle"],
      ['1" ID × 1-1/4" OD × 1" bronze flange bushing', "2", "Hub"],
      ['3/8" × 4-1/2" grade-8 bolts, nylocs, fender washers', "4", "Base plate to T1 rails"],
      ['3/8" U-bolt for 2" square tube', "1", "Outrigger to T1 end rail"],
      ['3-1/2" steel sheave pulley, ≥ 1,000 lb rated, sealed bearing', "1", "On mast"],
      ['3/16" 7×19 galvanized cable, vinyl coated, swaged loops', "8 ft", "Two lengths: 4 ft + 4 ft"],
      ['Screw-pin shackles 1/4" (WLL ≥ 1,000 lb)', "4", "Eyes, scale, pin"],
      ["Short chain + turnbuckle", "1", "Fine slack adjustment"],
      ["Test chain, 3/16\" grade 70, 3 ft + 2 quick links", "1", "Lever eye → scale → mast clevis for isometric tests"],
      ['Plate loading pin, 2" sleeve, with top eye', "1", "Max 200 lb loaded"],
      ["Digital crane scale, peak hold, ≥ 300 kg", "1", "Inline between cable and lever eye"],
      ['1/2" quick-release pins with lanyard', "2", "Lock + spare"],
      ['1/2" × 3" stop pins with rubber sleeve', "2", "Travel stops"],
      ['1" ID sealed bearings', "2", "H2 spinning head"],
      ["Loop resistance bands, light → heavy set", "1 set", "Accommodating resistance"],
      ["Rubber floor pad / crash mat for the plates", "1", "Weight rests here at start"]]
st += [P("Hardware and purchased parts", H2), tbl(hw, [4.3*inch, .7*inch, 2.5*inch])]
st += [PageBreak()]
# Sheet 6
st += [P("Sheet 6 · Build sequence", H2)] + [P(f"{i+1}. {x}") for i, x in enumerate([
    "Cut and drill the base plate. Clamp it on the T1 table in place of pad B and transfer-drill the 4 rail holes. Fit crush tubes.",
    "Ream the axle holes in both cheeks <b>together</b> (clamped) so they line up. Tack cheeks to the base plate, 4-1/2\" apart, centred on the pivot point.",
    "Fit the lever + hub + bushings + axle. Check it swings freely with no side play before welding the cheeks out fully.",
    "Weld the stop/lock plate to the rear cheek. Drill the plate and lever lock hole <b>together</b> with the lever pinned at 0°.",
    "Weld eye tabs, handle socket, outrigger, mast, gussets, band pegs and pulley clevis.",
    "Grind every edge smooth. Powder coat; mask the bushing bores and the socket bore.",
    "Assemble: pulley, cable, scale, shackles, turnbuckle, loading pin. Set the slack so the plates just lift when the lever leaves 0°."])]
acc = [["Check", "Pass if", "✓"],
       ["Mount", "Trainer and table move as one unit under a hard shove; no rocking on the bolts", ""],
       ["Pivot", "Lever swings -15° → 90° smoothly, no side play, no binding", ""],
       ["Stops", "Stop pins hold a 200 lb cable load at every hole without bending", ""],
       ["Lock", "Lock pin holds a full-effort isometric at 0°, 45° and 90°", ""],
       ["Test chain", "Mast and chain hold a full-effort pull at 0° with no visible flex; scale reads", ""],
       ["Cable", "Runs true in the sheave at all three heights, no rubbing on steel edges", ""],
       ["Scale", "Reads a known weight within 2%", ""],
       ["Edges", "No sharp edges or pinch points within reach of the hand or forearm", ""]]
st += [P("Acceptance test", H2), tbl(acc, [1*inch, 5.9*inch, .6*inch])]
st += [P("Safety rules (print and post next to the trainer)", H2)] + [P("• " + x) for x in [
    "Always set a <b>stop pin</b> before launch work — never let the lever run free to 90° with your arm on it.",
    "Same safety position as a real pull: eyes on your hand, shoulder behind it, body turns toward the arm, never away.",
    "Never stand or put feet under hanging plates. Plates rest on the floor pad at the start.",
    "Inspect cable, shackles and pins before every session. Frayed cable = replace, not repair.",
    "Isometrics: build to max over 2–3 seconds, don't jerk into a locked lever.",
    "Pain on the inside of the elbow, a pop, numbness or tingling = stop the session."]]
st += [PageBreak()]
# Sheet 7 program
st += [P("Sheet 7 · Launch Trainer program", H1),
       P("Two trainer sessions a week, at least 48 hours apart, on top of table practice. Warm up 10–15 minutes first (bands, light wrist work, a few easy reps on the trainer). Find your numbers in week 1, then progress by the scale, not by feel.", B)]
prot = [["Block", "How", "Dose", "Why"],
        ["1 · Isometric test", "Pull the sheave pin. Shackle the 12\" eye → scale → test chain → mast 12\" hole. Set chain length for 0°, then 15°, 30°, 45°. Build to max over 2 s, hold 3 s. Record the peak.", "2 efforts per angle, 2 min rest", "Your baseline, and the load % for everything else"],
        ["2 · Launch hits", "Stop pin at 30°. Load 30–50% of your 0° isometric. Set, wait for GO from the ref caller, explode to the stop.", "6 × 3, 60–90 s between reps", "Fast-twitch, reaction, rate of force — the start"],
        ["3 · Contrast pairs", "One 5-s heavy isometric at 0°, rest 60 s, then 3 launch hits.", "4 rounds", "Heavy effort primes the fast reps that follow"],
        ["4 · Band speed", "Bands only, eye at 8\". Fast reps 0° → 45°, controlled return.", "5 × 5", "Accommodating resistance — fastest where it's lightest"],
        ["5 · Heavy drives", "Load 70–85%, eye at 12\", stop pin at 60°. Drive smooth and hard through the range.", "4 × 3–5", "Raw strength through the arc"],
        ["6 · Negatives (advanced)", "Load 90–110%. Partner helps lever to 45°, you resist it back toward 0° over 3–5 s.", "3 × 3, Rigger rank and up", "Overload and tendon strength"],
        ["7 · Style work", "H4 offset head at ±40° (pronation = toproll, supination = hook). Light, 10–15 reps.", "2–3 × 12", "Wrist control for your style"]]
st += [tbl(prot, [1.15*inch, 3.1*inch, 1.35*inch, 1.9*inch])]
st += [P("Sample week", H2), tbl([["Day", "Session"],
        ["Mon", "Blocks 2 + 3 + 7 (speed day)"],
        ["Wed", "Table practice — partner pulls, refereed"],
        ["Fri", "Blocks 5 + 4 (+ 6 if Rigger rank or above) (strength day)"],
        ["Every 4th week", "Deload: half volume, then re-test Block 1 and log new numbers"]], [1.3*inch, 6.2*inch])]
st += [P("Progression rules", H2)] + [P("• " + x) for x in [
    "Launch hits: add 2.5–5 lb when every rep in every set is still <b>fast</b>. If speed drops, end the set — slow, tired reps stop training speed.",
    "Heavy drives: add 5 lb when you get all reps with clean form and the arm feels 4/5 or better the next day.",
    "Isometrics are the scoreboard. Log every test in the GRAWL Force Tracker (website → Tools) — chart your 0° and 30° numbers over time.",
    "Novices (under 6 months): Blocks 1, 4 and light 2 only, for the first 8 weeks. Tendons adapt slower than muscle."]]
st += [Spacer(1, 6), P("General training information, not medical advice. Check with a doctor or physical therapist if you have an existing elbow, shoulder or wrist injury.", S)]
doc.build(st)
print("ok")
