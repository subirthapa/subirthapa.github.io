import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageStat
FONT='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
def watermark(src,dst,text='© SUBIR THAPA'):
    im=Image.open(src).convert('RGB'); W,H=im.size
    fs=max(11,round(min(W,H)*0.0209)); font=ImageFont.truetype(FONT,fs)
    sp=round(fs*0.22)  # letter spacing
    widths=[font.getlength(c) for c in text]; tw=sum(widths)+sp*(len(text)-1)
    m=round(min(W,H)*0.03); x0=W-round(W*0.07)-tw; y0=H-round(H*0.09)-fs
    # pick white or dark based on area brightness
    box=im.crop((int(x0)-4,int(y0)-4,int(x0+tw)+4,int(y0)+fs+4)).convert('L'); lum=ImageStat.Stat(box).mean[0]; light=lum>195; mid=110<lum<=195
    col=(30,30,30,61) if light else ((255,255,255,125) if mid else (255,255,255,86))
    lay=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(lay); x=x0
    for c,w in zip(text,widths): d.text((x,y0),c,font=font,fill=col); x+=w+sp
    # underline below SUBIR THAPA (skip the © and space)
    ux0=x0+widths[0]+widths[1]+2*sp; uy=y0+round(fs*1.32); th=max(1,round(fs*0.07))
    d.rectangle([ux0,uy,x0+tw,uy+th-1],fill=col)
    if not light:
        sh=Image.new('RGBA',im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh); x=x0
        for c,w in zip(text,widths): ds.text((x+1,y0+1),c,font=font,fill=(0,0,0,130 if mid else 49)); x+=w+sp
        ds.rectangle([ux0+1,uy+1,x0+tw+1,uy+th],fill=(0,0,0,130 if mid else 49))
        lay=Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(1.0)),lay)
    out=Image.alpha_composite(im.convert('RGBA'),lay).convert('RGB')
    out.save(dst,quality=85,optimize=True,progressive=True)
if __name__=='__main__': watermark(sys.argv[1],sys.argv[2])
