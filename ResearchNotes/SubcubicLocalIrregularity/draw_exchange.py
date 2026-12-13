"""Regenerate the exchange figure with ReportLab."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor, white

pdf = Canvas("exchange.pdf", pagesize=(494, 126), invariant=True)
pdf.setTitle("A swap at a branch of the tree")
ink = HexColor("#203947")
aqua = HexColor("#006B6B")
muted = HexColor("#647986")
warm = HexColor("#9A4934")
light = HexColor("#ECF4F3")
pdf.setLineCap(1)

def label(x, y, text, color=ink, font="Helvetica", size=10):
    pdf.setFillColor(color)
    pdf.setFont(font,size)
    pdf.drawCentredString(x, y, text)

def edge(a, b, col=ink, dots=False, wide=False):
    pdf.setLineWidth(1.7 if wide else 1.35)
    pdf.setStrokeColor(col)
    pdf.setDash([1,3] if dots else [])
    pdf.line(*a,*b)
    pdf.setDash([])

def point(x,y,letter,branch=False,dy=-16):
    pdf.setFillColor(aqua if branch else white)
    pdf.setLineWidth(1.6)
    pdf.setStrokeColor(aqua if branch else ink)
    pdf.circle(x,y,3.65,fill=1,stroke=1)
    label(x,y+dy,letter,ink,"Times-Italic",13)

def tail(x,y,up=True):
    d=1 if up else -1
    edge((x,y),(x+13,y+12*d))
    edge((x+13,y+12*d),(x+25,y+23*d),muted,True)

def arms(x,y,d):
    for sign in [1,-1]:
        edge((x,y),(x+d*19,y+12*sign),ink)
        edge((x+d*19,y+12*sign),(x+d*39,y+23*sign),muted,True)

top=94
bot=31
edge((5,62),(489,62),HexColor("#DEE7E7"))
for y, heading, a,b,d in [(top,"Before","3","2","1"),(bot,"After","3","1","2")]:
    label(32,y-3,heading,aqua,"Helvetica-Bold",10)
    edge((180,y),(240,y),warm,wide=True)
    edge((240,y),(268,y),warm,wide=True)
    edge((268,y),(317,y),warm,True,True)
    edge((317,y),(345,y),warm,wide=True)
    tail(180,y)
    tail(345,y)
    label(210,y+6,b,warm,"Helvetica-Bold",10)
    label(254,y+6,d,warm,"Helvetica-Bold",10)
    label(331,y+6,d,warm,"Helvetica-Bold",10)
    if y==top:
        arms(110,y,-1)
        edge((110,y),(180,y),aqua,wide=True)
        label(145,y+6,a,aqua,"Helvetica-Bold",10)
        point(110,y,"v",True)
    else:
        arms(415,y,1)
        edge((345,y),(415,y),aqua,wide=True)
        label(380,y+6,a,aqua,"Helvetica-Bold",10)
        point(415,y,"s",True)
    point(180,y,"w",y==top)
    point(240,y,"p")
    point(345,y,"x",y==bot)
pdf.showPage()
pdf.save()
