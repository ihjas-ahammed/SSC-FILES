"""Create the Day 5 illustration crops and exact vector diagrams."""
from pathlib import Path
import fitz
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets"
DESIGN = ROOT / "textbook-designs"
OUT.mkdir(exist_ok=True)
for name, n, names in [
    ('cues', 3, 'game tree clusters singletons merge classes prior mistake array'),
    ('teaching', 2, 'prune streets jars bars')
]:
    src = Image.open(DESIGN / (name+'.png')).convert('RGB')
    for i, slug in enumerate(names.split()):
        y, x = divmod(i, n)
        w, h = src.width // n, src.height // n
        tile = src.crop((x*w+7, y*h+7, (x+1)*w-7, (y+1)*h-7))
        box = ImageChops.difference(tile, Image.new('RGB',tile.size,'white')).convert('L').point(lambda a: 255 if a>55 else 0).getbbox()
        l,t,r,b = box
        tile.crop((max(0,l-5), max(0,t-5), min(tile.width,r+5), min(tile.height,b+5))).save(OUT/(slug+'.png'),optimize=True)
Image.open(DESIGN/'cover.png').convert('RGB').save(DESIGN/'cover.jpg',quality=91,optimize=True)
G, M, O, P, W, B = [(0,.29,.24),(.81,.95,.88),(.92,.31,.06),(1,.90,.76),(1,1,1),(.35,.43,.45)]
def start(h=86):
    global doc,p
    doc=fitz.open()
    p=doc.new_page(width=150,height=h)
def save(name):
    doc.save(OUT/(name+'.pdf'),deflate=True)
    p.get_pixmap(matrix=fitz.Matrix(3,3)).save(OUT/(name+'.png'))
    doc.close()
def line(a,b,c=G,w=1.7):
    p.draw_line(a,b,color=c,width=w)
def label(x,y,t,size=12,c=G):
    t=str(t)
    p.insert_text((x-fitz.get_text_length(t,fontname='hebo',fontsize=size)/2,y+size*.35),t,fontname='hebo',fontsize=size,color=c)
def box(x,y,w,h,fill=M,c=G):
    p.draw_rect(fitz.Rect(x,y,x+w,y+h),color=c,fill=fill,width=1)
def node(x,y,v,hot=False):
    p.draw_circle((x,y),12,color=O if hot else G,fill=P if hot else M,width=1.4)
    label(x,y,v,10 if len(str(v))>2 else 13)
def fork(x,y,d,values,hot=False):
    for i,v in enumerate(values):
        z=x+(2*i-1)*d
        line((x,y),(z,y+33),O if hot and i else G)
        node(z,y+33,v,hot and i)
for name,root,a,b in [('minimax','MAX',[4,8],[2,9]),('cutmin','MAX',7,[4,'?']),('cutmax','MIN',5,[8,'?'])]:
    start(96)
    for x,children in [(39,a),(111,b)]:
        line((75,15),(x,48))
        if isinstance(children,list):
            fork(x,48,19,children,name!='minimax')
            node(x,48,'MIN' if root=='MAX' else 'MAX')
        else:
            node(x,48,children)
    node(75,15,root)
    save(name)
for name,who,a,b in [('alpha','MAX',6,4),('beta','MIN',9,5)]:
    start(83)
    fork(75,14,40,[a,b],True)
    node(75,14,who)
    label(35,71,'available',11)
    label(115,71,'new',11)
    save(name)
for name,vals in [('window',[(19,'3','lower'),(83,'7','test'),(131,'10','upper')]),('gap',[(15,'-3',''),(87,'0',''),(135,'2','')]),('tie',[(15,'0','A'),(75,'2','B'),(135,'4','C')])]:
    start(66)
    line((4,30),(146,30),B)
    line((vals[0][0],30),(vals[-1][0],30),O,4)
    for x,t,l in vals:
        line((x,24),(x,36))
        label(x,12,l,11)
        label(x,49,t)
    save(name)
start()
for y,vs in [(22,[9,2]),(61,[2,9])]:
    label(26,y,'visit',11)
    line((56,y),(116,y),O)
    line((98,y-4),(104,y),O)
    line((98,y+4),(104,y),O)
    for x,v in zip([60,119],vs):node(x,y,v)
save('order')
start(110)
for i in range(6):
    line((26+i*19,7),(26+i*19,98),M,1)
    line((26,98-i*17),(133,98-i*17),M,1)
line((26,7),(26,98))
line((26,98),(133,98))
line((45,64),(83,64),O,3)
line((83,64),(83,13),O,3)
for x,y,t in [(45,64,'A'),(83,13,'B')]:
    p.draw_circle((x,y),3,fill=G,color=G)
    label(x+12,y-5,t,11)
for x,t in [(45,1),(83,3)]:label(x,105,t,10)
for y,t in [(64,2),(13,5)]:label(14,y,t,10)
save('axes')
start(94)
for i,a in enumerate(' ABC'):
    for j,b in enumerate(' ABC'):
        x,y=6+j*35,3+i*22
        if i*j:
            box(x,y,34,21,P if i<j else M,W)
        label(x+17,y+10,(a+b).strip() if i!=j else ('0' if i else ''),11)
save('matrix')
for name,data,scale in [('minimum',[('AB',6),('AC',4),('BC',3)],13),('decision',[('A',.18),('B',.12)],410)]:
    start(28*len(data)+6)
    for i,(a,v) in enumerate(data):
        y=6+i*28
        label(14,y+10,a)
        box(30,y,v*scale,19,M if i==0 else P,G if i==0 else O)
        label(126,y+10,v)
    save(name)
for name,frac,l,r in [('posterior',.4,'A : 6','B : 9'),('error',.8,'80%','20%')]:
    start(58)
    x=5+140*frac
    box(5,23,x-5,29)
    box(x,23,145-x,29,P,O)
    for k,txt,top in [((5+x)/2,l,'A'),((145+x)/2,r,'B')]:
        label(k,37,txt,11)
        label(k,11,top if name=='error' else 'matches',10)
    save(name)
start(68)
for i in range(10):
    box(5+14*i,22,14,23,P if i==0 else M if i<5 else W)
label(40,11,'A')
label(110,11,'B')
line((12,45),(12,58),O)
label(42,58,'marked',11)
save('joint')
start(75)
for x,t in [(37,'12 from A'),(113,'8 from B')]:
    line((x,23),(75,51),O)
    box(x-33,3,66,23)
    label(x,15,t,11)
box(25,48,100,24,P,O)
label(75,60,'all marked',11)
save('evidence')
def row(y,vs,hot=-1,top=False):
    w=140/len(vs)
    for i,v in enumerate(vs):
        x=5+w*i
        box(x,y,w,25,P if hot==i else M,O if hot==i else G)
        label(x+w/2,y+12,v)
        if top:label(x+w/2,y-11,i+1,10,B)
for name,vs,hot in [('index',[8,6,9,2],1),('loop',[1,2,3,4,5],0),('equal',[4,4],1),('extend',[2,6,6],2),('restart',[7,8,9,3],3)]:
    start(72)
    row(22,vs,hot,True)
    if name=='loop':
        line((36,53),(144,53),O)
        label(90,63,'loop visits',10)
    else:
        label(75,61,{'index':'previous cell','equal':'same value','extend':'append','restart':'drop'}[name],11)
    save(name)
for name,first,second in [('write',[4,7,2],[4,'?',2]),('initial',[1,2,3,1],[1,2,3,'?'])]:
    start(90)
    row(3,first,1 if name=='write' else 3)
    label(75,45,'write' if name=='write' else 'test, then update',11)
    row(61,second,1 if name=='write' else 3)
    save(name)
