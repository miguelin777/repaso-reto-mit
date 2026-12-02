from PIL import Image, ImageDraw, ImageFont
R = (229, 57, 53)
f = ImageFont.truetype("arialbd.ttf", 30)
def marca(src, dst, marcas):
    im = Image.open(src).convert("RGB"); d = ImageDraw.Draw(im)
    for n, (x0, y0, x1, y1), pos in marcas:
        d.rounded_rectangle((x0, y0, x1, y1), radius=14, outline=R, width=5)
        bx, by = (x1 - 10, y0 - 22) if pos == "der" else (x0 - 26, y0 - 22)
        d.ellipse((bx, by, bx + 40, by + 40), fill=R)
        d.text((bx + 20, by + 20), str(n), fill="white", font=f, anchor="mm")
    im.save(dst, quality=85)
marca("raw14.png", "dia14.jpg", [
    (1, (76, 342, 232, 418), "der"), (2, (486, 342, 642, 418), "der"), (3, (896, 342, 1052, 418), "der"),
    (4, (78, 472, 292, 508), "der"), (5, (898, 510, 1190, 550), "der"), (6, (62, 604, 478, 636), "der")])
marca("raw15.png", "dia15.jpg", [
    (1, (142, 344, 690, 398), "der"), (2, (142, 446, 690, 502), "der"),
    (3, (756, 286, 1252, 345), "der"), (4, (756, 356, 1252, 415), "der"), (5, (756, 426, 1252, 485), "der")])
Image.open("raw16.png").convert("RGB").save("dia16.jpg", quality=85)
