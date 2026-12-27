from pathlib import Path
from lxml import html
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,Table,TableStyle,PageBreak,KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from PIL import Image as PILImage
from html import escape
from io import BytesIO
import fitz
pdfmetrics.registerFont(UnicodeCIDFont('HYSMyeongJo-Medium'))
pdfmetrics.registerFont(TTFont('DejaVu', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DejaVuBold', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
out=Path(__file__).resolve().parents[1] / 'downloads'
def rich(n):
 t=escape((n.text or '').replace('·',' / ').replace('–','-').replace('—','-').replace('×',' x '))
 for c in n:
  txt=rich(c)
  if c.tag=='a':txt=f'<link href="{escape(c.get("href",""),quote=True)}" color="#126b50">{txt}</link>'
  t+=txt+escape((c.tail or '').replace('·',' / ').replace('–','-').replace('—','-').replace('×',' x '))
 return t
for p in out.glob('*.html'):
 root=html.fromstring(p.read_text());ko=root.get('lang')=='ko';cv='-cv-' in p.name
 font='HYSMyeongJo-Medium' if ko else 'DejaVu'; bold=font if ko else 'DejaVuBold'
 def style(name,size,leading,fg='#203129',after=4,before=0,f=None):
  return ParagraphStyle(name,fontName=f or font,fontSize=size,leading=leading,textColor=colors.HexColor(fg),spaceAfter=after,spaceBefore=before,wordWrap='CJK' if ko else None)
 styles={'h1':style('h1',24,29,'#14362c',8,f=bold),'h2':style('h2',13,17,'#126b50',5,8,bold),'h3':style('h3',11,14,'#203129',3,4,bold),'p':style('p',10.3 if cv else 11,15 if cv else 16,after=5),'meta':style('meta',8.5,12,'#50645c',4),'tag':style('tag',9,12,'#50645c',2),'footer':style('footer',8.5,12,'#50645c',3),'pagehead':style('pagehead',10,14,'#126b50',7,f=bold),'hero':style('hero',11.5,16,'#126b50',4)}
 def convert(n):
  tag=n.tag;cl=n.get('class','')
  if tag in ('h1','h2','h3','p'):
   return [Paragraph(rich(n),styles.get(cl,styles[tag]))]
  if cl=='grid':
   cells=[]
   for child in n:
    img=child.find('img');caption=child.find('p')
    pp=(p.parent/img.get('src')).resolve()
    im=PILImage.open(pp).convert('RGB');im.thumbnail((700,460));b=BytesIO();im.save(b,format='JPEG',quality=82);b.seek(0)
    width=min(230,im.width);height=width*im.height/im.width
    if height>130:width*=130/height;height=130
    cells.append([Image(b,width=width,height=height),Paragraph(rich(caption),styles['meta'])])
   t=Table([cells],colWidths=[246]*len(cells));t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4)]))
   return [Spacer(1,6),t]
  children=[]
  for c in n:children+=convert(c)
  if cl=='entry':return [KeepTogether(children)]
  return children
 pages=root.xpath('//body/div[@class="page"]') or root.xpath('//body')
 flow=[]
 for i,n in enumerate(pages):
  if i:flow.append(PageBreak())
  flow+=convert(n)
 def footer(canvas,doc):
  canvas.setStrokeColor(colors.HexColor('#d4e4dd')); canvas.line(43,32,552,32)
  canvas.setFont(font,8);canvas.setFillColor(colors.HexColor('#50645c'));canvas.drawString(43,21,'jun5007.github.io');canvas.drawRightString(552,21,str(doc.page))
 dest=p.with_suffix('.pdf')
 doc=SimpleDocTemplate(str(dest),pagesize=A4,leftMargin=43,rightMargin=43,topMargin=35,bottomMargin=42,title=root.xpath('//title/text()')[0],author='Seokjun Lee')
 doc.build(flow,onFirstPage=footer,onLaterPages=footer)
 d=fitz.open(dest);print(dest.name,len(d),dest.stat().st_size,[len(x.get_links()) for x in d], 'jun5007' in d[0].get_text(),d[0].get_text()[:60])
