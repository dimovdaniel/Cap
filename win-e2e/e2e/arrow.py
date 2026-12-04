# arrow.py <png> <x> <y>: bounding box of non-background pixels in the 120x120 box whose top-left is the
# hotspot (x, y), background = the pixel 150 px left of the hotspot. Prints "w=.. h=.. bbox=..".
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGB"); x, y = int(sys.argv[2]), int(sys.argv[3])
bg = im.getpixel((max(0, x - 150), y))
xs, ys = [], []
for yy in range(max(0, y - 4), min(im.height, y + 120)):
    for xx in range(max(0, x - 4), min(im.width, x + 120)):
        p = im.getpixel((xx, yy))
        if sum(abs(a - b) for a, b in zip(p, bg)) > 30:
            xs.append(xx); ys.append(yy)
if xs:
    print(f"w={max(xs) - min(xs) + 1} h={max(ys) - min(ys) + 1} bbox={min(xs)},{min(ys)},{max(xs)},{max(ys)} bg={bg} size={im.size}")
else:
    print(f"w=0 h=0 bg={bg} size={im.size}")
