"""Portable Pillow renderer for the existing Geck Inspect four-scene format."""
import json
import math
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1080, 1920
NAVY, MINT, WHITE = '#090c11', '#9ff0c8', '#f6fafd'
FONT_DIR = Path('/usr/share/fonts/truetype/dejavu')
FONT_FILES = ('DejaVuSans-Bold.ttf', 'DejaVuSansMono-Bold.ttf', 'DejaVuSans.ttf')


def ease(t):
    return 1 - (1 - min(1, max(0, t))) ** 4


@lru_cache(maxsize=256)
def font(kind, size):
    path=FONT_DIR / FONT_FILES[kind]
    if not path.is_file() and sys.platform == 'darwin':
        path=Path('/System/Library/Fonts/Supplemental') / ('Arial Bold.ttf','Courier New Bold.ttf','Arial.ttf')[kind]
    return ImageFont.truetype(str(path), size)


@lru_cache(maxsize=64)
def fitted(value, size, width, kind):
    while size > 12:
        f = font(kind, size)
        if f.getlength(value) <= width:
            return f
        size -= 1
    raise ValueError(f'Cannot fit scene text: {value}')


def text(draw, value, xy, size, width, fill, kind=0):
    f = fitted(value, size, width, kind)
    draw.text(xy, value, font=f, fill=fill, anchor='lt')


def box(draw, x, y, w, h, fill, radius=0):
    if w > 0 and h > 0:
        draw.rounded_rectangle((int(x), int(y), int(x+w), int(y+h)),
                               radius=min(radius, int(w/2), int(h/2)), fill=fill)


def dark_gradient():
    mask = Image.new('L', (1, H))
    for y in range(H):
        top = min(1, max(0, (805-y)/755))
        bottom = min(1, max(0, (y-1000)/530))
        mask.putpixel((0, y), round(255*max(top**0.58, bottom**0.58)))
    return mask.resize((W, H))


@lru_cache(maxsize=1)
def gradient():
    return dark_gradient()


def frame_photo(im, width, height, zoom, fx, fy):
    k = max(width/im.width, height/im.height)*zoom
    crop_w, crop_h = width/k, height/k
    x = max(0, min(im.width-crop_w, fx*im.width-crop_w/2))
    y = max(0, min(im.height-crop_h, fy*im.height-crop_h/2))
    return im.transform((width, height), Image.Transform.EXTENT,
                        (x, y, x+crop_w, y+crop_h), Image.Resampling.BICUBIC)


def paint(plan, photo, i):
    t, n = i/30, i//90
    u = t - n*3
    intro, end = ease(u/.42), ease((u-2.8)/.2)
    row, (fx, fy) = plan['scenes'][n], plan['focus']
    sky = '#' + plan.get('accent', 'A8D8FF').lstrip('#')
    image = Image.new('RGB', (W, H), NAVY)
    full = n in (0, 2)
    x = 0 if full else 72
    y = 0 if full else round(620+45*(1-intro))
    fw, fh = (W, 1660) if full else (936, 574)
    zoom = [1.02, 1.18, 1.32, 1.04][n] + (-.05 if n == 1 else .045)*u + end*.07
    pic = frame_photo(photo, fw, fh, zoom, fx+.018*math.sin(t*1.6), fy)
    if full:
        image.paste(pic, (x,y))
        image.paste(NAVY, (0,0,W,H), gradient())
    else:
        mask = Image.new('L', (fw, fh))
        ImageDraw.Draw(mask).rounded_rectangle((0,0,fw-1,fh-1), radius=40, fill=255)
        image.paste(pic, (x,y), mask)
        ImageDraw.Draw(image).rounded_rectangle((x,y,x+fw,y+fh), radius=40, outline=sky, width=2)
    d = ImageDraw.Draw(image)
    up = 0 if n == 0 else 76*(1-intro)
    for j in range(4):
        x = 76+j*227
        box(d,x,264,211,6,'#46515a',3)
        box(d,x,264,211*(1 if j<n else u/3 if j==n else 0),6,MINT,3)
    text(d,'GECK INSPECT   /   '+row[0],(76,303),29,875,MINT,1)
    text(d,row[1],(69,344+up),110,908,WHITE)
    text(d,row[2],(69,459+up),110,904,sky)
    b = 30*(1-intro)+8*math.sin(t*3)
    for j in range(4):
        left, high = j%2 == 0, j<2
        x = 123-b if left else 957+b
        y = 683-b if high else 1127+b
        box(d,x-(0 if left else 55),y,60,5,WHITE,2)
        box(d,x,y-(0 if high else 55),5,60,WHITE,2)
    p = ease((u-.14)/.32)
    yy = 1180+30*(1-p)
    box(d,77,yy,475*p,84,MINT,16)
    if p > .8:
        text(d,row[3],(102,yy+21),44,424,NAVY,1)
    drift = 33*(1-ease((u-.16)/.38))
    text(d,row[4],(75,1294+drift),54,873,WHITE,2)
    text(d,row[5],(75,1361+drift),54,872,WHITE,2)
    box(d,76,1484,58+90*ease(u/.55),5,sky,2)
    text(d,'geckinspect.com',(76,1510),41,797,MINT if n==3 else sky,1)
    if end > 0:
        width = round(W*end)
        if width > 0:
            region = image.crop((0,0,width,H))
            image.paste(Image.blend(region,Image.new('RGB',region.size,MINT),.13),(0,0))
    return image


def showcase(plan, photos, i):
    n=i//90
    u=(i%90)/30
    row=plan['scenes'][n]
    im=photos[n]
    # The whole animal remains in view, including landscape photos. A subdued
    # background crop fills the vertical canvas without fabricating detail.
    from PIL import ImageFilter
    image=Image.new('RGB',(W,H),NAVY)
    d=ImageDraw.Draw(image)
    sky='#c8e6cf'
    text(d, 'CRESTED GECKOS', (70,230), 30, 840, MINT,1)
    text(d,row[1],(70,284),91,850,WHITE)
    text(d,row[2],(70,385),82,850,sky)
    # Fit rather than overcrop. Keep the foreground framed and warm;
    # zoom gently within 1–5% over each three-second scene.
    backdrop=frame_photo(im, 960, 830,1.04,.5,.5).filter(ImageFilter.GaussianBlur(38))
    backdrop=Image.blend(backdrop,Image.new('RGB',backdrop.size,NAVY),.38)
    image.paste(backdrop,(60,530))
    scale=1+.04*ease(u/3)
    picture=ImageOps.contain(im,(int(915*scale),int(790*scale)),Image.Resampling.LANCZOS)
    image.paste(picture,((W-picture.width)//2,530+(830-picture.height)//2))
    d=ImageDraw.Draw(image)
    text(d,row[3]+' / 04',(70,1402),35,700,MINT,1)
    if n==3:
        text(d,'Explore visible clues in Morph ID.',(70,1460),43,846,WHITE,2)
        text(d,'Photos cannot confirm genetics.',(70,1517),40,846,sky,2)
        text(d,'geckinspect.com',(70,1582),43,846,MINT,1)
    else:
        text(d,row[4],(70,1460),56,846,WHITE)
    return image


def main():
    # Swift positional protocol has a flag before the output path.
    if len(sys.argv) != 5 or sys.argv[3] not in ('--raw','--preview'):
        raise SystemExit('Usage: motion_portable.py PLAN PHOTO --raw|--preview OUTPUT.mp4')
    plan = json.loads(Path(sys.argv[1]).read_text())
    source=Path(sys.argv[2])
    photo = ImageOps.exif_transpose(Image.open(source)).convert('RGB')
    photos=[ImageOps.exif_transpose(Image.open(source.parent/f'{n}.webp')).convert('RGB') for n in plan.get('scene_photos',[])]
    preview, root = sys.argv[3] == '--preview', Path(sys.argv[4]).with_suffix('')
    for i in range(360):
        sample = i == 0 or i%90 == 45
        if preview and not sample:
            continue
        image = showcase(plan, photos, i) if plan.get('format')=='showcase' else paint(plan, photo, i)
        if sample:
            path = Path(str(root) + ('-cover.png' if i == 0 else f'-shot-{i//90}.jpg'))
            image.save(path, quality=94)
        if not preview:
            sys.stdout.buffer.write(image.convert('RGBA').tobytes('raw','BGRA'))


if __name__ == '__main__':
    main()
