"""TALKTALK app icon generator (Pillow). Run from repo root: python3 scripts/make_icons.py"""
from PIL import Image, ImageDraw

S = 1024

def rounded(draw, box, r, fill):
    draw.rounded_rectangle(box, radius=r, fill=fill)

def make():
    img = Image.new("RGB", (S, S), "#111113")
    d = ImageDraw.Draw(img)
    # accent bubble (back, bottom-right)
    rounded(d, (455, 470, 860, 770), 110, "#4E7DFF")
    d.polygon([(700, 748), (836, 852), (610, 762)], fill="#4E7DFF")
    # white bubble (front, top-left)
    rounded(d, (160, 215, 720, 600), 140, "#FFFFFF")
    d.polygon([(235, 575), (176, 700), (345, 594)], fill="#FFFFFF")
    # dots inside white bubble
    for cx in (305, 440, 575):
        d.ellipse((cx - 42, 366 - 42, cx + 42, 366 + 42), fill="#111113")
    # dots inside accent bubble
    for cx in (590, 690):
        d.ellipse((cx - 24, 620 - 24, cx + 24, 620 + 24), fill="#FFFFFF")
    return img

def main():
    img = make()
    img.resize((512, 512), Image.LANCZOS).save("icon-512.png")
    img.resize((192, 192), Image.LANCZOS).save("icon-192.png")
    img.resize((180, 180), Image.LANCZOS).save("apple-touch-icon.png")
    img.resize((32, 32), Image.LANCZOS).save("favicon-32.png")
    print("ok")

if __name__ == "__main__":
    main()
