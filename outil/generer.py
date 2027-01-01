"""Convertit le Markdown du dossier R4 en PDF. Python 3, reportlab et Pillow."""
from pathlib import Path
import sys,re
from xml.sax.saxutils import escape
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph,Table,TableStyle,Image
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor as C
from PIL import Image as PIL
base=Path(__file__).resolve().parents[1]
src=Path(sys.argv[1]) if len(sys.argv)>1 else base/'dossier/rapport.md'
dest=Path(sys.argv[2]) if len(sys.argv)>2 else base/'Rapport-4.pdf'
for f,d in [(Path('C:/Windows/Fonts'),'calibri'),(Path('/usr/share/fonts/truetype/dejavu'),'DejaVuSans')]:
 if (f/(d+'.ttf')).exists():break
for name,s in [('R',''),('B','b' if d=='calibri' else '-Bold')]:
 pdfmetrics.registerFont(TTFont(name,str(f/(d+s+'.ttf'))))
navy=C('#203D65');teal=C('#008DA5');body=C('#202F3A');gray=C('#516A82');edge=C('#BBCEDB')
W,H=A4;left=56;wide=W-left*2
c=Canvas(str(dest),pagesize=A4);c.setTitle('Rapport 4 – La Fabrique de Noël');c.setAuthor('Khaled Melliti')
pages=src.read_text(encoding='utf-8-sig').strip().split('\n---\n')
def line(y,col):
 c.setStrokeColor(col);c.setLineWidth(.9);c.line(left,y,W-left,y)
def label(t,y,size=9,col=gray,font='R',right=False):
 c.setFont(font,size);c.setFillColor(col);(c.drawRightString if right else c.drawString)(W-left if right else left,y,t)
def par(t,size=11,font='R',col=body):
 t=re.sub(chr(96)+'([^'+chr(96)+']+)'+chr(96),r'<font color="#165978">\1</font>',escape(t))
 return Paragraph(t,ParagraphStyle('normal',fontName=font,fontSize=size,leading=size*1.27,textColor=col))
def draw(p,gap=9):
 global y
 _,h=p.wrap(wide,H);y-=h;p.drawOn(c,left,y);y-=gap
for i,page in enumerate(pages,1):
 lines=page.strip().splitlines();title=lines.pop(0).lstrip('# ')
 if i==1:
  label('OTERIA   ·   BACHELOR 1   ·   2026–2027',682,10,teal,'B');label('Fondamentaux des réseaux   ·   Séances 1 à 8',661,11)
  label('Rapport 4',532,38,navy,'B');label(title,500,22,navy);line(480,teal);y=462
  label('Khaled Melliti',273,16,body,'B');label('Infrastructure réseau et services Linux',254,11);label('31 décembre 2026 et 1er janvier 2027',236,11)
 else:
  label('Rapport 4   ·   La Fabrique de Noël',807);label('Khaled Melliti',807,right=True);line(801,edge)
  line(42,edge);label('OTERIA   ·   B1   ·   Fondamentaux des réseaux',28,8);label(f'{i} sur {len(pages)}',28,8,right=True)
  c.bookmarkPage(str(i));c.addOutlineEntry(title,str(i));y=778;draw(par(title,21,'B',navy),5);line(y,teal);y-=15
 while lines:
  t=lines.pop(0).strip()
  if not t:continue
  if t.startswith('## '):y-=4;draw(par(t[3:],14,'B',navy),6)
  elif t.startswith('|'):
   rows=[t]
   while lines and lines[0].startswith('|'):rows.append(lines.pop(0))
   rows=[[s.strip() for s in r.strip('|').split('|')] for r in rows]
   widths=[max(7,min(43,max(len(r[j]) for r in rows))) for j in range(len(rows[0]))]
   if "Couche OSI" in rows[0]:widths=[22,17,36,23,29,25]
   data=[[par(s,9.5,'R' if k else 'B',body if k else C('#ffffff')) for s in r] for k,r in enumerate(rows) if k!=1]
   a=Table(data,colWidths=[wide*v/sum(widths) for v in widths])
   a.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),navy),('ROWBACKGROUNDS',(0,1),(-1,-1),[C('#edf5f8'),C('#ffffff')]),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LINEBELOW',(0,0),(-1,-1),.3,edge),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]));draw(a,12)
  elif t.startswith('!['):
   cap,path=re.match(r'!\[(.*?)\]\((.*?)\)',t).groups();p=src.parent/path
   with PIL.open(p) as im:w,h=im.size
   scale=min(wide/w,(510 if path.startswith("console") else 310)/h);draw(Image(str(p),w*scale,h*scale),4);draw(par(cap,9,'R',gray))
  elif t.startswith('~~~'):
   while lines and not lines[0].startswith('~~~'):draw(par(lines.pop(0).replace(' ','\u00a0'),8.4,'Courier',navy),1)
   if lines:lines.pop(0)
   y-=8
  elif t.startswith('https://github.com/'):
   draw(par(t,10,'B',teal));c.linkURL(t,(left,y,left+wide,y+23),relative=0)
  else:draw(par(t))
 print(i,round(y))
 if y<50:raise ValueError('Débordement page '+str(i))
 c.showPage()
c.save()
