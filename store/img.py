from PIL import Image, ImageDraw, ImageFont
def scene(w,h,title=False):
    s=2; W,H=w*s,h*s
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(61+185*t),int(111+74*t),int(181-43*t)))
    hz=int(H*.62)
    for i in range(12):
        x=i*W/12; bh=H*(.18+(i*7%5)*.06)
        d.rectangle([x,hz-bh,x+W/13,hz],fill=(52,44,70))
        for k in range(int(bh/(H*.05))):
            for j in range(3):
                wx=x+W/13*(.14+j*.3); wy=hz-bh+H*.02+k*H*.05
                d.rectangle([wx,wy,wx+W/13*.15,wy+H*.022],fill=(255,217,138))
    d.rectangle([0,hz,W,H],fill=(52,54,59))
    d.polygon([(W*.49,hz),(W*.51,hz),(W*.55,H),(W*.45,H)],fill=(255,224,138))
    cx=W*(.74 if title else .5); u=min(W,H)*.11; b=H*.9
    for a in(-1,1): d.rounded_rectangle([cx+a*u*1.45-u*.35,b-u*.5,cx+a*u*1.45+u*.35,b+u*.45],u*.2,fill=(20,20,20))
    d.rounded_rectangle([cx-u*1.8,b-u*1.5,cx+u*1.8,b],u*.4,fill=(196,32,43))
    d.rounded_rectangle([cx-u*1.25,b-u*2.6,cx+u*1.25,b-u*1.3],u*.45,fill=(196,32,43))
    d.rounded_rectangle([cx-u*.95,b-u*2.35,cx+u*.95,b-u*1.6],u*.2,fill=(34,51,68))
    for a in(-1,1): d.rounded_rectangle([cx+a*u*1.2-u*.3,b-u*1.1,cx+a*u*1.2+u*.3,b-u*.75],u*.1,fill=(255,90,60))
    if title:
        f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(H*.15))
        d.text((W*.06,H*.1),'Ville Libre',font=f,fill='white',stroke_width=4,stroke_fill=(40,30,50))
    return im.resize((w,h),Image.LANCZOS)
scene(512,512).save('store/icone-512.png')
scene(1024,500,True).save('store/presentation-1024x500.png')
