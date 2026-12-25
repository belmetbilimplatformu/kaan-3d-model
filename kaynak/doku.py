"""KAAN dokuları (tamamı kodla çizilir, fotoğraf kullanılmaz): 21x14 m, 200 px/m. Kırmızı: parlaklık, Yeşil: çizgi derinliği. Ölçü: gerçek üstten kare (30 px = 1 m)."""
import numpy as np, cv2
S=200; W,H=int(21.6*S),int(14.6*S); rg=np.random.default_rng(3)
P=lambda y,x:(int(((y-86)/30)*S),int((x/30+7.3)*S))      # y: burundan kuyruğa (kare px), x: yana
base=np.full((H,W),.80,'f4'); L=np.zeros((H,W),'f4')
def cz(p,k=3,v=1.):
    for s in(1,-1): cv2.polylines(L,[np.array([P(y,s*x) for y,x in p],np.int32)],False,v,k,cv2.LINE_AA)
def pul(p,adim=.16):
    for s in(1,-1):
        for (y0,x0),(y1,x1) in zip(p,p[1:]):
            n=int(np.hypot(y1-y0,x1-x0)/30/adim)
            for i in range(n+1):
                q=P(y0+(y1-y0)*i/max(n,1),s*(x0+(x1-x0)*i/max(n,1))); cv2.circle(L,(q[0],q[1]+s*9),2,.5,-1,cv2.LINE_AA)
def panel(p,ton):
    for s in(1,-1): cv2.fillPoly(base,[np.array([P(y,s*x) for y,x in p],np.int32)],ton)
# panel tonları
for i in range(260):
    y,x=rg.uniform(150,700),rg.uniform(0,200); a,b=rg.uniform(12,50),rg.uniform(8,30); panel([(y,x),(y+a,x),(y+a,x+b),(y,x+b)],float(rg.uniform(.73,.87)))
base=cv2.GaussianBlur(base,(0,0),1.2)
zz=lambda y,x0,x1,d,n:[(y+(d if i%2 else 0),x0+(x1-x0)*i/n) for i in range(n+1)]
A=[ # silah yuvası kapakları, iniş takımı kapakları, erişim panelleri
 zz(318,0,30,9,4)+[(486,30)]+zz(486,30,0,9,4), [(318,1.2),(492,1.2)], [(318,15),(490,15)],
 zz(205,0,9,7,2)+[(282,9),(289,0)], [(205,.8),(286,.8)],
 [(512,34),(505,48),(505,66),(560,66),(567,50),(560,34),(512,34)], [(512,50),(562,50)],
 [(350,38),(345,56),(440,60),(446,38),(350,38)], [(300,34),(300,60)], [(400,30),(400,74)],[(455,30),(455,74)],[(500,0),(500,34)],[(575,0),(575,92)],[(600,8),(600,60)],
 [(130,0),(130,17)],[(165,0),(165,21)],[(240,0),(240,29)],[(262,0),(262,30)],
 [(415,86),(520,206)],[(424,82),(530,206)], [(584,92),(556,204)],[(574,130),(596,134)],[(468,128),(585,128)],[(500,165),(576,165)],[(440,100),(590,100)],[(480,86),(540,206)],[(545,90),(545,205)],
 [(622,78),(668,152)],[(705,86),(690,152)],[(655,70),(712,120)]]
for p in A: cz(p,4); pul(p)
for i in range(26):
    y,x=rg.uniform(300,560),rg.uniform(6,62); r=rg.uniform(1.6,4.6); cz([(y-r,x),(y,x+r),(y+r,x),(y,x-r),(y-r,x)],2,.7)
for i in range(16):
    s=1 if i%2 else -1; q=P(rg.uniform(300,600),s*rg.uniform(4,60)); cv2.circle(L,q,int(rg.uniform(8,20)),.75,3,cv2.LINE_AA)
# kir: hava akışı yönünde (arkaya doğru) izler
kir=np.zeros((H,W),'f4')
for i in range(420):
    x0=int(rg.uniform(.1*W,.9*W)); y0=int(np.clip(rg.normal(H/2,H*.17),0,H-1)); u=int(rg.uniform(120,900)); k=int(rg.uniform(2,16)); cv2.line(kir,(x0,y0),(min(W-1,x0+u),y0),float(rg.uniform(.05,.28)),k)
kir=cv2.GaussianBlur(kir,(0,0),sigmaX=60,sigmaY=5); g=cv2.resize(rg.random((36,54),dtype='f4'),(W,H),interpolation=cv2.INTER_CUBIC)
yy,xx=np.mgrid[0:H,0:W].astype('f4'); my=(yy/S-7.3)*30; mx=xx/S*30+86
# ısı ve is: lülelerin önü, kapak kenarları
isi=np.exp(-((mx-640)/26)**2)*np.exp(-((np.abs(my)-34)/26)**2); kl=cv2.GaussianBlur(L,(0,0),9)
b=np.clip(base*(1-.80*L)*(1-.55*kl)*(1-kir*1.25)*(.88+.24*g)*(1-.55*isi),0,1)
# yazı ve işaretler: küçük uyarı üçgenleri, kapak numarası çizgileri (okunur metin yok)
r=np.zeros((H,W),'f4')
for y,x in((330,44),(430,20),(500,58),(545,40),(560,130),(300,20),(236,14)):
    for s_ in(1,-1): q=P(y,s_*x); cv2.polylines(r,[np.array([[q[0],q[1]-15],[q[0]+15,q[1]+11],[q[0]-15,q[1]+11]])],True,1.,4,cv2.LINE_AA); cv2.line(r,(q[0]+26,q[1]),(q[0]+88,q[1]),.8,5)
dal=np.zeros((H,W),'f4')
for k,w in((26,.6),(60,.4)): dal+=w*cv2.resize(rg.random((int(k*.68),k),dtype='f4'),(W,H),interpolation=cv2.INTER_CUBIC)
ton=np.float32([.500,.470,.440]); rk=np.clip(b[...,None]*ton*1.25,0,1); rk=rk*(1-r[...,None])+np.float32([.10,.11,.62])*r[...,None]      # BGR
cv2.imwrite('govde_renk.png',cv2.resize((np.clip(rk,0,1)**.85*255).astype('u1'),(4096,2768),interpolation=cv2.INTER_AREA))
h=cv2.resize(np.clip((1-L)*.8+dal*.20,0,1),(4096,2768),interpolation=cv2.INTER_AREA); h=cv2.GaussianBlur(h,(0,0),1); gx=cv2.Sobel(h,cv2.CV_32F,1,0)*1.1; gy=cv2.Sobel(h,cv2.CV_32F,0,1)*1.1; n=np.dstack([np.ones_like(h),gy,-gx]); n/=np.linalg.norm(n,axis=2,keepdims=True); cv2.imwrite('govde_normal.png',((n*.5+.5)*255).astype('u1'))
# kuyruk: Türk bayrağı (2893 sayılı kanundaki oranlar: G=1, boy 1,5; ay dış 1/2, iç 0,4, yıldız 1/4)
k=np.full((1024,1024,3),(122,116,108),'u1'); g_=250; x0,y0=430,190; cv2.rectangle(k,(x0,y0),(x0+int(1.5*g_),y0+g_),(23,10,227),-1,cv2.LINE_AA); c=(x0+g_*.5,y0+g_*.5)
cv2.circle(k,(int(c[0]),int(c[1])),int(g_*.25),(255,255,255),-1,cv2.LINE_AA); cv2.circle(k,(int(c[0]+g_*.0625),int(c[1])),int(g_*.2),(23,10,227),-1,cv2.LINE_AA)
yc=(c[0]+g_*.0625-g_*.2+g_/3+g_*.125,c[1]); cv2.fillPoly(k,[np.array([[yc[0]-np.cos(q*np.pi/5)*g_*(.125 if q%2==0 else .125*.382),yc[1]+np.sin(q*np.pi/5)*g_*(.125 if q%2==0 else .125*.382)] for q in range(10)]).round().astype(np.int32)],(255,255,255),cv2.LINE_AA)
for q in((60,60,964,60),(60,860,964,860),(700,60,700,1000)): cv2.line(k,q[:2],q[2:],(78,74,70),4,cv2.LINE_AA)
cv2.imwrite('kuyruk.png',k)
