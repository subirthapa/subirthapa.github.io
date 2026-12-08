import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageStat

FONT = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
STRETCH = 1.10  # horizontal stretch of the mark


def _mark(text, font, fs, sp, col, shadow):
    """Draw the mark (text + underline under the name) on its own transparent canvas."""
    widths = [font.getlength(c) for c in text]
    tw = sum(widths) + sp * (len(text) - 1)
    pad = 4
    w, h = int(tw) + pad * 2 + 2, int(fs * 1.6) + pad * 2
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ux0 = pad + widths[0] + widths[1] + 2 * sp
    uy = pad + round(fs * 1.32)
    th = max(1, round(fs * 0.07))
    if shadow:
        sh = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        ds = ImageDraw.Draw(sh)
        x = pad
        for c, cw in zip(text, widths):
            ds.text((x + 1, pad + 1), c, font=font, fill=shadow)
            x += cw + sp
        ds.rectangle([ux0 + 1, uy + 1, pad + tw + 1, uy + th], fill=shadow)
        lay = Image.alpha_composite(lay, sh.filter(ImageFilter.GaussianBlur(1.0)))
    top = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(top)
    x = pad
    for c, cw in zip(text, widths):
        d.text((x, pad), c, font=font, fill=col)
        x += cw + sp
    d.rectangle([ux0, uy, pad + tw, uy + th - 1], fill=col)
    lay = Image.alpha_composite(lay, top)
    return lay.resize((round(w * STRETCH), h), Image.LANCZOS), pad


def watermark(src, dst, text='© SUBIR THAPA'):
    im = Image.open(src).convert('RGB')
    W, H = im.size
    fs = max(11, round(min(W, H) * 0.0209))
    font = ImageFont.truetype(FONT, fs)
    sp = round(fs * 0.22)
    tw = (sum(font.getlength(c) for c in text) + sp * (len(text) - 1)) * STRETCH
    x0 = W - round(W * 0.07) - tw
    y0 = H - round(H * 0.09) - fs
    box = im.crop((int(x0) - 4, int(y0) - 4, int(x0 + tw) + 4, int(y0) + fs + 4)).convert('L')
    lum = ImageStat.Stat(box).mean[0]
    light, mid = lum > 195, 110 < lum <= 195
    if light:
        col, shadow = (30, 30, 30, 46), None
    elif mid:
        col, shadow = (255, 255, 255, 94), (0, 0, 0, 98)
    else:
        col, shadow = (255, 255, 255, 65), (0, 0, 0, 37)
    mark, pad = _mark(text, font, fs, sp, col, shadow)
    out = im.convert('RGBA')
    out.alpha_composite(mark, (int(x0 - pad * STRETCH), int(y0 - pad)))
    out.convert('RGB').save(dst, quality=85, optimize=True, progressive=True)


if __name__ == '__main__':
    watermark(sys.argv[1], sys.argv[2])
