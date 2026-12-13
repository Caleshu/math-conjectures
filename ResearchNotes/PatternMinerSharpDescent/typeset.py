"""Optional PDF rebuild using TeX for math and vector page furniture."""
from pathlib import Path
import io,sys,subprocess,tempfile
from pypdf import PdfReader,PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
base=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory(prefix="sharp-proof-") as work:
    result=subprocess.run(["pdflatex","-halt-on-error","-interaction=nonstopmode","-no-shell-escape","-output-directory="+work,"Proof.tex"],cwd=base,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors='replace')
    if result.returncode:print(result.stdout[-1500:]);raise SystemExit(1)
    print('\n'.join(t for t in result.stdout.splitlines() if any(z in t for z in ['Warning:','Overfull','Output written'])))
    source=PdfReader(str(Path(work)/"Proof.pdf"))
    out=PdfWriter()
    titles=["THE SHARP EXAMPLE","REDUCTION","ENUMERATION","EXACT INVERSION","INDEPENDENT CHECK"]
    print('pages',len(source.pages))
    for i,page in enumerate(source.pages,1):
        layer=io.BytesIO()
        sheet=canvas.Canvas(layer,pagesize=(612,792),invariant=True)
        sheet.setFillColor(HexColor("#09665E"))
        sheet.setFont("Helvetica-Bold",8.6)
        sheet.drawString(70.5,752,"KAZHDAN-LUSZTIG POLYNOMIALS")
        sheet.setFillColor(HexColor("#445565"))
        sheet.setFont("Helvetica",8.4)
        sheet.drawRightString(541.5,752,titles[i-1] if i<=len(titles) else '')
        sheet.setStrokeColor(HexColor("#89AEA9"))
        sheet.setLineWidth(.55)
        sheet.line(70.5,743,541.5,743)
        sheet.line(70.5,49,541.5,49)
        sheet.setFont("Helvetica",8.5)
        sheet.drawString(70.5,34,"Common right descents in length-thirteen intervals")
        sheet.setFont("Helvetica-Bold",8.5)
        sheet.drawRightString(541.5,34,f"{i}  /  {len(source.pages)}")
        sheet.save()
        page.merge_page(PdfReader(layer).pages[0])
        out.add_page(page)
    out.add_metadata({"/Title":"A sharp bound for common right descents in length-thirteen Bruhat intervals","/Subject":"An exact finite proof of Conjecture B.4.7 and a counterexample to B.6.1"})
    out.write(base/"Proof.pdf")
    print('PDF saved')
