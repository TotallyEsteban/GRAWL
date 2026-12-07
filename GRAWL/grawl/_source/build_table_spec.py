"""GRAWL competition table — fabrication spec sheet (PDF)."""
import math, sys
from reportlab.lib.pagesizes import letter, landscape
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, KeepTogether, NextPageTemplate)
from reportlab.graphics.shapes import Drawing, Rect, Line, String, Circle, Polygon, Group
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

OUT = sys.argv[1]
RED = colors.HexColor("#e2231a"); CASE = colors.HexColor("#1b1c1e"); STEEL = colors.HexColor("#8a9099")
LINE = colors.HexColor("#c9c5bc"); DIM = colors.HexColor("#1d4ed8"); PLY = colors.HexColor("#e9dcc3"); GRID = colors.HexColor("#eeeeee")
ss = getSampleStyleSheet()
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
    c.setFont("Helvetica", 8.5); c.drawString(1.25*inch, h - 0.33*inch, "Competition Table — Fabrication Spec")
    c.drawRightString(w - 0.5*inch, h - 0.33*inch, f"Dwg GRAWL-T1 · {REV}")
    # title block
    c.setStrokeColor(CASE); c.setLineWidth(0.6); c.setFillColor(colors.HexColor("#555")); c.setFont("Helvetica", 7.5)
    y = 0.32*inch
    c.drawString(0.5*inch, y, "INCHES UNLESS NOTED · DO NOT SCALE · BREAK ALL EDGES · Tol: layout ±1/16, frame ±1/8, height ±1/4")
    c.drawRightString(w - 0.5*inch, y, f"Sheet {c.getPageNumber()}")
    c.restoreState()

# ---------- drawing helpers ----------
def dim_h(g, x1, x2, y, label, s, off=0, fs=7.5):
    """horizontal dimension line at drawing-y y (already scaled), extension from off"""
    g.add(Line(x1, y, x2, y, strokeColor=DIM, strokeWidth=0.6))
    for x in (x1, x2):
        g.add(Line(x, y - 3, x, y + 3, strokeColor=DIM, strokeWidth=0.6))
    g.add(String((x1 + x2)/2, y + 2.5, label, fontName="Helvetica", fontSize=fs, fillColor=DIM, textAnchor="middle"))

def dim_v(g, x, y1, y2, label, fs=7.5, left=True):
    g.add(Line(x, y1, x, y2, strokeColor=DIM, strokeWidth=0.6))
    for y in (y1, y2):
        g.add(Line(x - 3, y, x + 3, y, strokeColor=DIM, strokeWidth=0.6))
    st = String(x - 4 if left else x + 4, (y1 + y2)/2 - 2.5, label, fontName="Helvetica", fontSize=fs, fillColor=DIM, textAnchor="end" if left else "start")
    g.add(st)

def label(g, x, y, t, fs=7.5, col=CASE, anchor="start", bold=False):
    g.add(String(x, y, t, fontName="Helvetica-Bold" if bold else "Helvetica", fontSize=fs, fillColor=col, textAnchor=anchor))

def leader(g, x1, y1, x2, y2, t, anchor="start", fs=7.5):
    g.add(Line(x1, y1, x2, y2, strokeColor=CASE, strokeWidth=0.5)); g.add(Circle(x1, y1, 1.3, fillColor=CASE, strokeColor=None))
    label(g, x2 + (3 if anchor == "start" else -3), y2 - 2.5, t, fs, anchor=anchor)

def rotrect(cx, cy, L, W, ang):
    """polygon points for rectangle centred cx,cy length L along angle ang (rad), width W"""
    ux, uy = math.cos(ang), math.sin(ang); vx, vy = -uy, ux
    pts = []
    for a, b in ((-L/2, -W/2), (L/2, -W/2), (L/2, W/2), (-L/2, W/2)):
        pts += [cx + a*ux + b*vx, cy + a*uy + b*vy]
    return pts

# ---------- geometry (table coords, inches; origin = Puller A's left front corner, x along 36", y toward Puller B) ----------
TW, TD = 36.0, 26.0
CL = TD/2                       # centre line y
PAD = 7.0; PAD_IN = 2.0; OFF = 1.75   # elbow pad size, inset from puller edge, lateral offset of pad centre
padA = (TW/2 + OFF - PAD/2, PAD_IN)                 # lower-left corner, right-arm config
padB = (TW/2 - OFF - PAD/2, TD - PAD_IN - PAD)
pegA = (1.0, CL); pegB = (TW - 1.0, CL)               # A's off (left) hand peg at left end; B's at right end
# touch pad A: outer end 2-3/4 from A's peg, angled toward A's elbow pad inner-left corner
inner = (padA[0] - 5.0, padA[1] + PAD)            # 5" left of A's pad inside corner
outer = (pegA[0] + 2.6, pegA[1] - 1.0)            # ≈2.79" from peg centre
ang = math.atan2(inner[1] - outer[1], inner[0] - outer[0])
tpL, tpW = 10.0, 2.0
tpA_c = (outer[0] + math.cos(ang)*tpL/2 - math.sin(ang)*(-tpW/2), outer[1] + math.sin(ang)*tpL/2 + math.cos(ang)*(-tpW/2))
tpB_c = (TW - tpA_c[0], TD - tpA_c[1])
ANG_DEG = math.degrees(ang)

def plan_view(scale=13.0, leftarm=False):
    pad_x0, pad_y0 = 50, 46
    W = TW*scale + 110; H = TD*scale + 96
    d = Drawing(W, H); g = Group(); d.add(g)
    X = lambda x: pad_x0 + (TW - x if leftarm else x)*scale
    Y = lambda y: pad_y0 + y*scale
    # top
    g.add(Rect(X(0) if not leftarm else X(TW), Y(0), TW*scale, TD*scale, fillColor=colors.HexColor("#2a2c2f"), strokeColor=CASE, strokeWidth=1.2))
    # frame (hidden) dashed
    for (x0, y0, w, h) in [(0, 0, TW, 2), (0, TD-2, TW, 2), (0, 2, 2, TD-4), (TW-2, 2, 2, TD-4), (2, 9, TW-4, 2), (2, 15, TW-4, 2)]:
        xa = X(x0) if not leftarm else X(x0 + w)
        g.add(Rect(xa, Y(y0), w*scale, h*scale, fillColor=None, strokeColor=STEEL, strokeWidth=0.5, strokeDashArray=[3, 2]))
    # centre line
    g.add(Line(X(pegA[0]), Y(CL), X(pegB[0]), Y(CL), strokeColor=colors.HexColor("#ffb02e"), strokeWidth=2))
    # elbow pads
    for (px, py) in (padA, padB):
        xa = X(px) if not leftarm else X(px + PAD)
        g.add(Rect(xa, Y(py), PAD*scale, PAD*scale, fillColor=RED, strokeColor=colors.white, strokeWidth=0.8))
    # touch pads
    for (cx, cy), a in ((tpA_c, ang), (tpB_c, ang + math.pi)):
        pts = rotrect(cx, cy, tpL, tpW, a)
        pts = [X(v) if i % 2 == 0 else Y(v) for i, v in enumerate(pts)]
        g.add(Polygon(pts, fillColor=RED, strokeColor=colors.white, strokeWidth=0.8))
    # pegs
    for (px, py) in (pegA, pegB):
        g.add(Circle(X(px), Y(py), 0.5*scale, fillColor=colors.HexColor("#d0d3d7"), strokeColor=colors.white))
    # labels (white on dark)
    W_ = colors.white
    label(g, X(padA[0] + PAD/2), Y(padA[1] + PAD/2) - 3, "ELBOW PAD A", 7, W_, "middle", True)
    label(g, X(padB[0] + PAD/2), Y(padB[1] + PAD/2) - 3, "ELBOW PAD B", 7, W_, "middle", True)
    label(g, X(tpA_c[0]), Y(tpA_c[1] - 2.6), "TOUCH PAD A", 7, W_, "middle", True)
    label(g, X(tpB_c[0]), Y(tpB_c[1] + 2.1), "TOUCH PAD B", 7, W_, "middle", True)
    label(g, X(TW/2), Y(CL) + 4, "CENTRE LINE  (peg to peg)", 7, colors.HexColor("#ffb02e"), "middle", True)
    label(g, X(pegA[0] + 1.2), Y(CL + 1.4), "PEG A", 7, W_, "end" if leftarm else "start", True)
    label(g, X(pegB[0] - 1.2), Y(CL - 2.2), "PEG B", 7, W_, "start" if leftarm else "end", True)
    # dims
    xl, xr = min(X(0), X(TW)), max(X(0), X(TW))
    dim_h(g, xl, xr, Y(0) - 24, '36"', scale)
    dim_v(g, xl - 22, Y(0), Y(TD), '26"')
    dim_v(g, xr + 18, Y(0), Y(PAD_IN), '2"', left=False)
    dim_v(g, xr + 18, Y(PAD_IN), Y(PAD_IN + PAD), '7"', left=False)
    dim_v(g, xr + 18, Y(CL), Y(TD), '13"', left=False)
    xa0 = X(padA[0]) if not leftarm else X(padA[0] + PAD); xa1 = X(padA[0] + PAD) if not leftarm else X(padA[0])
    xb0 = X(padB[0]) if not leftarm else X(padB[0] + PAD); xb1 = X(padB[0] + PAD) if not leftarm else X(padB[0])
    lo, hi = sorted([xa0, xa1]); lob, hib = sorted([xb0, xb1])
    dim_h(g, min(lo, lob), max(lo, lob), Y(TD) + 12, '3-1/2"', scale)
    v = (min(lo, lob) - xl)/scale; frac = {0.25: "-1/4", 0.5: "-1/2", 0.75: "-3/4"}.get(round(v % 1, 2), "")
    dim_h(g, xl, min(lo, lob), Y(TD) + 26, f'{int(v)}{frac}"', scale)
    label(g, X(TW/2), Y(0) - 40, "PULLER A STANDS HERE", 7.5, CASE, "middle", True)
    label(g, X(TW/2), Y(TD) + 40, "PULLER B STANDS HERE", 7.5, CASE, "middle", True)
    return d

def elevation(scale=6.6):
    ox, oy = 96, 22
    W, H = ox + 52*scale, oy + 50*scale
    d = Drawing(W, H); g = Group(); d.add(g)
    X = lambda x: ox + x*scale; Y = lambda y: oy + y*scale
    DK = colors.HexColor("#3a3d41")
    g.add(Line(X(-4), Y(0), X(40), Y(0), strokeColor=CASE, strokeWidth=1.2)); label(g, X(40), Y(0) - 10, "FLOOR", 7, anchor="end")
    for lx in (0, 34):
        g.add(Rect(X(lx + 0.6), Y(0), 0.8*scale, 0.5*scale, fillColor=colors.black))          # leveling foot
        g.add(Rect(X(lx), Y(0.5), 2*scale, 2*scale, fillColor=colors.HexColor("#555"), strokeColor=CASE))  # base foot end
        g.add(Rect(X(lx), Y(2.5), 2*scale, 34.5*scale, fillColor=DK, strokeColor=CASE))      # leg
    g.add(Rect(X(0), Y(37), 36*scale, 2*scale, fillColor=DK, strokeColor=CASE))             # top rail
    g.add(Rect(X(0), Y(39), 36*scale, 0.75*scale, fillColor=PLY, strokeColor=CASE))         # ply
    g.add(Rect(X(0), Y(39.75), 36*scale, 0.25*scale, fillColor=colors.HexColor("#111"), strokeColor=CASE))
    g.add(Rect(X(padA[0]), Y(40), 7*scale, 2*scale, fillColor=RED, strokeColor=CASE))
    g.add(Rect(X(4), Y(40), 8*scale, 4*scale, fillColor=RED, strokeColor=CASE))
    for px in (1, 35):
        g.add(Rect(X(px - 0.5), Y(37), 1*scale, 9*scale, fillColor=colors.HexColor("#c8ccd0"), strokeColor=CASE))
    for lx, sgn in ((2, 1), (34, -1)):
        g.add(Polygon([X(lx), Y(37), X(lx + sgn*4), Y(37), X(lx), Y(33)], fillColor=colors.HexColor("#666"), strokeColor=CASE))
    label(g, X(padA[0] + 3.5), Y(42.6), "elbow pad", 6.5, CASE, "middle")
    label(g, X(8), Y(44.6), "touch pad", 6.5, CASE, "middle")
    dim_v(g, X(-6), Y(0), Y(40), '40" to top surface')
    dim_v(g, X(-1.5), Y(40), Y(46), '6" peg')
    dim_v(g, X(39), Y(0), Y(42), '42" pad', left=False)
    dim_v(g, X(46), Y(0), Y(44), '44" pin', left=False)
    label(g, X(18), Y(20), "OPEN BELOW THE TOP ON PULLER SIDES", 7, CASE, "middle", True)
    label(g, X(18), Y(17.5), '(knee and foot room) · legs 32" apart inside', 7, CASE, "middle")
    label(g, X(18), Y(48), "SIDE ELEVATION — viewed from Puller A (right-arm setup)", 8, CASE, "middle", True)
    leader(g, X(2.2), Y(35), X(9), Y(30), '1/4" gusset, typ')
    leader(g, X(1), Y(1.5), X(9), Y(6), '2x2 base foot, 32" long (end-on)')
    return d

def detail_elbow():
    s = 16; d = Drawing(260, 150); g = Group(); d.add(g)
    ox, oy = 20, 30
    g.add(Rect(ox, oy, 7*s, 0.125*s*2, fillColor=colors.HexColor("#888"), strokeColor=CASE))
    g.add(Rect(ox, oy + 0.25*s, 7*s, 2*s, fillColor=RED, strokeColor=CASE))
    for bx in (2.0, 5.0):
        g.add(Rect(ox + bx*s - 2, oy - 1.75*s, 4, 1.75*s, fillColor=colors.HexColor("#999"), strokeColor=CASE))
    dim_h(g, ox, ox + 7*s, oy + 2.25*s + 10, '7" sq', s)
    dim_v(g, ox + 7*s + 14, oy + 0.25*s, oy + 2.25*s, '2" foam', left=False)
    dim_h(g, ox + 2*s, ox + 5*s, oy - 1.75*s - 8, '3" c-c', s)
    leader(g, ox + 7*s - 4, oy + 1, ox + 7*s + 20, oy - 8, '1/8" steel plate')
    leader(g, ox + 5*s, oy - 0.9*s, ox + 5*s + 60, oy - 0.9*s - 6, '1/4-20 x 1-3/4 studs, welded')
    label(g, ox, oy + 2.25*s + 26, "DETAIL 1 · ELBOW PAD (x2)", 8, CASE, bold=True)
    return d

def detail_touch():
    s = 13; d = Drawing(260, 150); g = Group(); d.add(g)
    ox, oy = 20, 34
    g.add(Rect(ox, oy, 10*s, 0.125*s*2, fillColor=colors.HexColor("#888"), strokeColor=CASE))
    g.add(Rect(ox, oy + 0.25*s, 10*s, 4*s, fillColor=RED, strokeColor=CASE))
    g.add(Rect(ox + 0.5*s, oy + 0.25*s, 9*s, 3.25*s, fillColor=None, strokeColor=colors.white, strokeDashArray=[2, 2]))
    for bx in (2.5, 7.5):
        g.add(Rect(ox + bx*s - 2, oy - 1.75*s, 4, 1.75*s, fillColor=colors.HexColor("#999"), strokeColor=CASE))
    dim_h(g, ox, ox + 10*s, oy + 4.25*s + 10, '10"', s)
    dim_v(g, ox + 10*s + 14, oy + 0.25*s, oy + 4.25*s, '4" high', left=False)
    label(g, ox + 5*s, oy + 2*s, "core + 1\" foam wrap", 7, colors.white, "middle")
    label(g, ox, oy + 4.25*s + 26, 'DETAIL 2 · TOUCH (PIN) PAD (x2) · 2" thick', 8, CASE, bold=True)
    return d

def detail_peg():
    s = 12; d = Drawing(200, 170); g = Group(); d.add(g)
    ox, oy = 70, 20
    g.add(Rect(ox - 1*s, oy, 2*s, 2*s, fillColor=colors.HexColor("#3a3d41"), strokeColor=CASE))  # end rail section
    g.add(Rect(ox - 1*s, oy + 2*s, 2*s, 0.75*s, fillColor=PLY, strokeColor=CASE))
    g.add(Rect(ox - 1*s, oy + 2.75*s, 2*s, 0.25*s, fillColor=colors.HexColor("#111"), strokeColor=CASE))
    g.add(Rect(ox - 0.5*s, oy - 0.2*s, 1*s, 9.2*s, fillColor=colors.HexColor("#c8ccd0"), strokeColor=CASE))
    dim_v(g, ox + 0.5*s + 16, oy + 3*s, oy + 9*s, '6" above top', left=False)
    dim_h(g, ox - 0.5*s, ox + 0.5*s, oy + 9*s + 8, '1" dia', s)
    leader(g, ox + 0.5*s, oy + 1*s, ox + 1*s + 12, oy + 0.6*s, "plug-weld in 2x2 end rail")
    label(g, 4, oy + 9*s + 26, "DETAIL 3 · HAND PEG (x2)", 8, CASE, bold=True)
    return d

def tbl(rows, widths, head=True, fs=8.8):
    data = [[Paragraph(str(c), CB if (head and i == 0) else C) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    st = [("GRID", (0,0), (-1,-1), 0.5, LINE), ("VALIGN", (0,0), (-1,-1), "TOP"), ("TOPPADDING", (0,0), (-1,-1), 3.5), ("BOTTOMPADDING", (0,0), (-1,-1), 3.5)]
    if head: st += [("BACKGROUND", (0,0), (-1,0), colors.HexColor("#ecebe7"))]
    t.setStyle(TableStyle(st)); return t

# ---------- document ----------
doc = BaseDocTemplate(f"{OUT}/GRAWL-Competition-Table-Spec.pdf", pagesize=letter, title="GRAWL Competition Table — Fabrication Spec", author="GRAWL")
fp = Frame(0.5*inch, 0.55*inch, letter[0] - 1*inch, letter[1] - 1.2*inch, id="p")
fl = Frame(0.5*inch, 0.55*inch, letter[1] - 1*inch, letter[0] - 1.2*inch, id="l")
doc.addPageTemplates([PageTemplate("port", [fp], onPage=chrome, pagesize=letter), PageTemplate("land", [fl], onPage=chrome, pagesize=landscape(letter))])
st = []

# Sheet 1 — summary
st += [P("Competition Table — Fabrication Spec", H1),
       P("Stand-up arm wrestling table, one unit, convertible right/left arm. Built to the World Armwrestling Federation (WAF) equipment dimensions so pullers train and compete on the same geometry used at sanctioned events. First build: <b>GRAWL-T1</b>.", B)]
key = [["Feature", "Spec", "Notes"],
       ["Table top", '36" long × 26" deep', '3/4" plywood + 1/4" closed-cell foam + marine vinyl'],
       ["Height", '40" floor → top surface', '42" to top of elbow pad · 44" to top of touch pad'],
       ["Elbow pads", '7" × 7" × 2" thick (×2)', '2" in from each puller\'s edge; pads overlap 3-1/2" in plan'],
       ["Touch (pin) pads", '10" long × 4" high × 2" thick (×2)', "Angled; outer end 2-3/4\" from peg; inner end 5\" from elbow pad inside corner"],
       ["Hand pegs", '1" dia × 6" above top (×2)', 'At each end, on the centre line (13" from each edge), 1" in from end'],
       ["Centre line", 'Peg to peg, 1" wide', "High-contrast (yellow/white) on black top"],
       ["Frame", '2" × 2" sq tube max', "WAF: no member wider than 2\""],
       ["Leg clearance", '≥ 28" between legs (36" dir) · ≥ 18" (26" dir)', 'This design: 32" × 22" inside'],
       ["Target weight", "90–120 lb", "Heavier = more stable. Add ballast plate if under 90 lb"]]
st += [P("Key dimensions", H2), tbl(key, [1.3*inch, 2.4*inch, 3.8*inch])]
st += [P("Coordinate system used on every sheet", H2),
       P('Origin (0,0) = Puller A\'s <b>left front corner</b> of the top, looking down. <b>X</b> runs along the 36" length, <b>Y</b> runs toward Puller B (26"). Centre line at Y = 13. Drawings show the <b>right-arm</b> setup; left-arm is the mirror image (Sheet 3).', B)]
st += [P("Build package", H2)]
st += [P(x) for x in ["Sheet 1 — Summary, key dimensions (this sheet)", "Sheet 2 — Plan view, right-arm layout, pad and peg coordinates",
                      "Sheet 3 — Left-arm layout + conversion hole pattern", "Sheet 4 — Side elevation, frame and base",
                      "Sheet 5 — Details: elbow pad, touch pad, peg", "Sheet 6 — Cut list, bill of materials, hardware",
                      "Sheet 7 — Finish, build sequence, acceptance test and sign-off"]]
st += [Spacer(1, 6), P("Source: WAF Rules, Section 2 — Equipment Specifications (waf-armwrestling.com). Touch-pad angle on these sheets is drawn from the WAF placement rule; mount touch pads on slotted holes and set the final angle with a plywood template checked against the official WAF table drawing before drilling the production top.", S)]
st += [NextPageTemplate("land"), PageBreak()]

# Sheet 2 — plan view
st += [P("Sheet 2 · Plan view — right-arm layout", H2), plan_view(9.4)]
coords = [["Item", "Corner / centre (X, Y)", "Size"],
          ["Elbow pad A", f'lower-left ({padA[0]:.2f}, {padA[1]:.2f})'.replace("16.25", "16-1/4").replace("2.00", "2"), '7 × 7'],
          ["Elbow pad B", f'lower-left ({padB[0]:.2f}, {padB[1]:.2f})'.replace("12.75", "12-3/4").replace("17.00", "17"), '7 × 7'],
          ["Peg A (A's left hand)", "centre (1, 13)", '1" dia'],
          ["Peg B (B's left hand)", "centre (35, 13)", '1" dia'],
          ["Touch pad A", f'outer end ≈ ({outer[0]:.1f}, {outer[1]:.1f}), runs {abs(ANG_DEG):.0f}° below the X axis toward pad A', '10 × 2 × 4 high'],
          ["Touch pad B", f'mirror of A through the table centre (18, 13)', '10 × 2 × 4 high']]
st += [tbl(coords, [1.6*inch, 5.2*inch, 1.4*inch])]
st += [PageBreak()]

# Sheet 3 — left arm + conversion
st += [P("Sheet 3 · Left-arm layout (mirror) and conversion", H2), plan_view(9.6, leftarm=True)]
conv = [["Hardware set", "Right-arm holes", "Left-arm holes"],
        ["Elbow pad A studs (3\" c-c, on pad centre line Y = 5.5)", "X = 18.25 and 21.25", "X = 14.75 and 17.75"],
        ["Elbow pad B studs (Y = 20.5)", "X = 14.75 and 17.75", "X = 18.25 and 21.25"],
        ["Touch pads", "A at left end / B at right end", "A at right end / B at left end (mirror)"],
        ["Pegs", "No change — pegs stay at both ends", "No change"]]
st += [tbl(conv, [3.6*inch, 2.3*inch, 2.3*inch]),
       P('Install 1/4-20 tee-nuts (4-prong, flanged) from underneath for <b>both</b> patterns. Plug the unused holes with flush black nylon caps. Converting the table = unbolt 4 pads, move, re-torque. Target under 5 minutes, no tools beyond a 7/16" socket.', B)]
st += [P('Pad offset rule: each elbow pad centre sits 1-3/4" off the table centre (X = 18) toward that puller\'s <b>pulling-arm</b> side, so the two pads overlap by half (3-1/2") — this lines the forearms up and puts the grip over the centre line. Touch pads sit on each puller\'s <b>off-hand</b> side, next to their peg.', S)]
st += [NextPageTemplate("port"), PageBreak()]

# Sheet 4 — elevation + frame
st += [P("Sheet 4 · Side elevation, frame and base", H2), elevation(6.6)]
st += [P("Frame construction", H2)] + [P(x) for x in [
    '<b>Top frame:</b> 2×2×11ga (0.120") square tube, outside dims flush with the top: 36" × 26". Two 36" long rails, two 22" end rails (between long rails). Two 32" stiffener rails along X at Y = 9–11 and Y = 15–17 (just inside the elbow pads) — clear of all pad stud holes.',
    '<b>Legs (×4):</b> 2×2×11ga, 34-1/2" long, welded under the corners of the top frame. Height stack: 1/2" leveling foot + 2" base foot + 34-1/2" leg + 2" top rail + 3/4" ply + 1/4" foam = <b>40"</b>. Leveling feet give ±1/2" to hit <b>40" ±1/4"</b> on uneven floors.',
    '<b>Base (H-style):</b> one 2×2 foot under each END (running the 26" direction), 32" long so it overhangs 3" past the top on each side for anti-tip. <b>No floor stretcher along the 36" direction</b> — it is a trip hazard for puller feet. Stiffen instead with 1/4" plate gussets (4"×4" triangles) at every leg-to-top-frame and leg-to-foot joint, plus an end stretcher 6" off the floor between the two legs at each end.',
    '<b>Puller sides (36" sides) stay open below the top</b> — no aprons or stretchers. Pullers need knee and foot room.',
    '<b>Leveling feet:</b> 4 × 1/2-13 swivel feet, 2" rubber pads, into welded 1/2-13 nuts or threaded inserts in the base feet.',
    '<b>Top attachment:</b> 3/4" ply bolted to the top frame with 8 × 1/4-20 flat-head bolts, countersunk flush, through tabs or drilled rail. Top must be removable (re-covering vinyl).']]
st += [PageBreak()]

# Sheet 5 — details
dt = Table([[detail_elbow(), detail_touch()]], colWidths=[3.75*inch, 3.75*inch])
st += [P("Sheet 5 · Details", H2), dt, Spacer(1, 4)]
dp = Table([[detail_peg(), [P("<b>Peg</b>", B), P('1" solid round bar (1018 CRS), 9-1/4" long. Drill 1-1/16" through the end rail top wall and the plywood at (1, 13) and (35, 13); peg passes through and is plug-welded to the inside of the bottom wall of the end rail and fillet-welded at the top wall. 6" exposed above the finished top. Ends radiused, edges broken. Finish: bare-polished or chrome — no powder coat on the grip zone (it chips).', C),
                                Spacer(1, 6), P("<b>Elbow pad</b>", B), P('1/8" steel plate 7"×7", two 1/4-20 × 1-3/4" studs welded underneath on the pad centre line, 3" apart. 2" high-density foam (closed cell or 2.8 lb+ HD polyurethane), square edges — <b>no rounded corners</b> (refs judge elbow fouls on the edge). Cover in marine vinyl, stapled/glued under the plate edge.', C),
                                Spacer(1, 6), P("<b>Touch pad</b>", B), P('Core: 2×4 hardwood or 2"×4" 11ga steel tube, 10" long. Wrap top and both faces with 1/2"–1" foam, cover in marine vinyl. Two 1/4-20 × 1-3/4 studs on a 1/8" × 2" × 10" base plate, 5" apart.', C)]]],
           colWidths=[2.6*inch, 4.9*inch])
dp.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP")]))
st += [dp]
st += [PageBreak()]

# Sheet 6 — cut list / BOM
cut = [["Mark", "Part", "Material", "Qty", "Cut length", "Notes"],
       ["F1", "Top frame long rail", '2×2×11ga sq tube', "2", '36"', "Square cut"],
       ["F2", "Top frame end rail", '2×2×11ga sq tube', "2", '22"', "Peg hole at centre"],
       ["F3", "Pad stiffener rail", '2×2×11ga sq tube', "2", '32"', "At Y = 9–11 and 15–17"],
       ["L1", "Leg", '2×2×11ga sq tube', "4", '34-1/2"', "Check stack-up before cutting all 4"],
       ["B1", "Base foot", '2×2×11ga sq tube', "2", '32"', "Weld 1/2-13 nut each end for feet"],
       ["B2", "End stretcher", '2×2×11ga sq tube', "2", '32"', '6" off floor, END sides only'],
       ["G1", "Gusset", '1/4" plate', "16", '4"×4" triangle', "Leg-to-frame and leg-to-foot"],
       ["P1", "Peg", '1" round bar 1018', "2", '9-1/4"', "Radius ends"],
       ["P2", "Elbow pad base", '1/8" plate', "2", '7"×7"', "2 studs each"],
       ["P3", "Touch pad base", '1/8" plate', "2", '2"×10"', "2 studs each"],
       ["T1", "Table top", '3/4" Baltic birch or ACX ply', "1", '36"×26"', "Corners radiused 1/2\""],
       ["T2", "Top foam", '1/4" closed-cell foam', "1", '36"×26"', "Contact cement"],
       ["T3", "Cover", "Marine vinyl, black", "1", '44"×34"', "Wraps under, staple 1\" o.c."]]
st += [P("Sheet 6 · Cut list", H2), tbl(cut, [0.55*inch, 1.4*inch, 1.6*inch, 0.4*inch, 0.95*inch, 2.6*inch])]
hw = [["Hardware / consumable", "Qty", "Notes"],
      ['1/4-20 × 1-3/4" studs (or hex bolts, heads welded)', "8", "Pads"],
      ['1/4-20 flanged tee-nuts', "12", "Both R and L patterns + spares"],
      ['1/4-20 flat-head bolts, 2"', "8", "Top to frame"],
      ['1/2-13 swivel leveling feet, 2" rubber pad', "4", ""],
      ['Elbow-pad foam, 2" HD, 7×7', "2", "Plus 2 spares"],
      ['Red marine vinyl (pads)', "1 yd", "GRAWL red"],
      ['1" yellow or white vinyl tape / sewn strip', "1", "Centre line, peg to peg"],
      ["Nylon hole plugs, 1/4\" flush, black", "8", "Unused pad holes"],
      ["Edge guard / foam pipe wrap", "optional", "On base feet and leg edges"],
      ["Powder coat", "—", "Gloss black frame (road-case look) or GRAWL red"]]
st += [P("Hardware and consumables", H2), tbl(hw, [3.6*inch, 0.6*inch, 3.3*inch])]
st += [P("Options for later builds", H2)] + [P(x) for x in [
    '<b>Knock-down legs</b> for touring: 2-1/2" sq sleeves welded under the top frame corners, legs pinned with 1/2" hitch pins.',
    '<b>Sponsor panels</b> on the two END sides only (below the pegs) — 1/8" ACM panels, 22"×30".',
    '<b>Riser platforms</b> (shorter pullers, per WAF): 1/2" ply boxes 4" high × 36" wide × 32" deep, notched for the base feet.',
    '<b>Sit-down / adaptive table:</b> same top, 28" to the top surface; seats 18" square, 18" high, front edge flush with the table edge, secured to a common platform.',
    '<b>Strap hooks</b> and chalk-bag hook on the end rails.',
    '<b>Launch Trainer mount (GRAWL-T2):</b> drill 8 × 13/32" through-holes with crush tubes in the B-side stiffener rail (Y 16) and long rail (Y 25) at X = 12.25, 20.25 (right arm) and 15.75, 23.75 (left arm). Recommended on every build — see the GRAWL-T2 spec.']]
st += [PageBreak()]

# Sheet 7 — finish / sequence / acceptance
st += [P("Sheet 7 · Build sequence", H2)]
st += [P(f"{i+1}. {x}") for i, x in enumerate([
    "Cut all tube; dry-fit top frame on a flat table, square to within 1/16\" (check diagonals).",
    "Tack top frame, then stiffener rails. Drill peg holes in end rails at centre. Fully weld.",
    "Cut ONE leg, mock up with base foot, ply, foam and a pad to confirm 40\" ±1/4\". Then cut the other three.",
    "Weld legs, base feet, end stretchers and gussets. Check for rack — table must not twist.",
    "Weld pegs. Grind and break every edge a hand or shin can touch.",
    "Powder coat (mask peg grip zone and threaded nuts).",
    "Cut and lay out plywood with a full-size paper template of Sheets 2 and 3. Drill pad holes (both patterns), install tee-nuts, drill peg holes.",
    "Foam + vinyl the top. Apply centre line. Build and cover pads.",
    "Assemble, level, run the acceptance test below."])]
acc = [["Check", "Pass if", "✓"],
       ["Height", '40" ±1/4" at all four corners, top level within 1/16" across', ""],
       ["Layout", "Pads and pegs within 1/16\" of Sheet 2 coordinates (use the template)", ""],
       ["Wobble", "Two adults lean full weight on opposite corners: no rock, no flex you can see", ""],
       ["Pull test", "250 lb (or two heavy pullers) pulling a strap around a peg sideways: peg doesn't move, table doesn't walk", ""],
       ["Live test", "10 full-effort practice pulls, refereed: no slide, no tip, pads don't shift", ""],
       ["Edges", "No sharp edges, weld spatter or exposed bolt ends anywhere", ""],
       ["Conversion", "R → L swap done in under 5 minutes", ""],
       ["Ref view", "Elbow pad edges sharp and visible; centre line clearly visible", ""]]
st += [P("Acceptance test", H2), tbl(acc, [1.1*inch, 5.8*inch, 0.6*inch])]
so = Table([["Built by:", "", "Date:", ""], ["Inspected by (GRAWL ref):", "", "Serial #:", "GRAWL-T1-001"]], colWidths=[1.8*inch, 2.6*inch, 0.8*inch, 2.3*inch], rowHeights=[26, 26])
so.setStyle(TableStyle([("FONT", (0,0), (-1,-1), "Helvetica", 9.5), ("LINEBELOW", (1,0), (1,-1), 0.6, CASE), ("LINEBELOW", (3,0), (3,-1), 0.6, CASE), ("VALIGN", (0,0), (-1,-1), "BOTTOM")]))
st += [P("Sign-off", H2), so, Spacer(1, 10),
       P("Safety: this table will see hundreds of pounds of sudden torque. If any weld, peg or pad mount shows cracking or movement, the table comes out of service until it's repaired and re-tested.", S)]
doc.build(st)
print("built", f"touch angle {ANG_DEG:.1f}°, outer {outer}, inner {inner}")
