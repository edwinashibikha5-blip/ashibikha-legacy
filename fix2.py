import zlib, struct, json

def make_png(size):
    gold = b"\xfb\xbf\x24\xff"
    navy = b"\x1e\x3a\x8a\xff"
    raw = bytearray()
    for y in range(size):
        raw.append(0)
        for x in range(size):
            in_v = abs(x - size//2) < size//12 and size//5 < y < size*4//5
            in_h = abs(y - size*2//5) < size//12 and size//4 < x < size*3//4
            raw.extend(gold if (in_v or in_h) else navy)
    def chunk(t, d):
        return struct.pack("!I", len(d)) + t + d + struct.pack("!I", zlib.crc32(t + d) & 0xffffffff)
    ihdr = struct.pack("!IIBBBBB", size, size, 8, 6, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw))) + chunk(b"IEND", b"")

open("icon-192.png", "wb").write(make_png(192))
open("icon-512.png", "wb").write(make_png(512))
open("manifest.json", "w").write(json.dumps({
    "name": "Family Legacy Devotional",
    "short_name": "Family Legacy",
    "start_url": "/index.html",
    "display": "standalone",
    "background_color": "#0f172a",
    "theme_color": "#1e3a8a",
    "icons": (
        {"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}
    )
}))

h = open("index.html").read()
lb, rb = chr(91), chr(93)
h = h.replace("P" + lb + "c-1" + rb, "P" + lb + "c-1" + rb)
h = h.replace("P[c-1]", "P" + lb + "c-1" + rb)
h = h.replace("m.toUpperCase()", "m" + lb + "0" + rb + ".toUpperCase()")
h = h.replace("querySelectorAll('.tab')", "querySelectorAll('.tab')" + lb + "0" + rb)
open("index.html", "w").write(h)
print("READY_TO_INSTALL!")
