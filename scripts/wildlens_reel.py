#!/usr/bin/env python3
"""Reel « Stillness » v12 — retours utilisateurs (03/12).
- Texte en gris foncé (y compris CTA « S'abonner »).
- Halo clair (ivoire) au lieu de l'ombre noire → lisibilité sur bandeaux assombris.
- Bandeaux haut/bas (fond flouté) assombris pour ne pas noyer la photo.
- Police : Space Grotesk Bold.
"""
import io
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

SRC = "/Users/jchavauxm5/PKA_JCH/tmp/wildlens-instagram-opening/robin.jpg"
OUT = "/Users/jchavauxm5/PKA_JCH/tmp/wildlens-instagram/stillness-reel-v13-silent.mp4"
FDIR = "/Users/jchavauxm5/PKA_JCH/tmp/wildlens-instagram/fonts"

F_REG = f"{FDIR}/SpaceGrotesk-Regular.ttf"
F_MED = f"{FDIR}/SpaceGrotesk-Medium.ttf"
F_BOLD = f"{FDIR}/SpaceGrotesk-Bold.ttf"

W, H, FPS, DUR = 1080, 1920, 30, 15
NF = FPS * DUR
DARK = (38, 36, 33, 255)          # gris foncé #262421
HALO = (248, 245, 240, 175)       # halo clair ivoire (lisibilité sur fond sombre)
BAND_DARKEN = 0.5                 # facteur d'assombrissement des bandeaux floutés

# --- base (fond flouté assombri + image nette centrée) ---
img = Image.open(SRC).convert("RGB")
bg = img.copy()
bg.thumbnail((W, H))
bg = bg.resize((max(W, bg.width), max(H, bg.height)))
left = (bg.width - W) // 2
top = (bg.height - H) // 2
bg = bg.crop((left, top, left + W, top + H)).filter(ImageFilter.GaussianBlur(18))
bg = ImageEnhance.Brightness(bg).enhance(BAND_DARKEN)   # assombrir les bandeaux

fg = img.copy()
fg = fg.resize((W, int(fg.height * W / fg.width)))
fy = (H - fg.height) // 2
base = bg.copy()
base.paste(fg, (0, fy))
base_rgba = base.convert("RGBA")


def text_overlay(text, font_path, size, fill=DARK):
    font = ImageFont.truetype(font_path, size)
    tmp = Image.new("RGBA", (4, 4))
    d = ImageDraw.Draw(tmp)
    bb = d.textbbox((0, 0), text, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad, off, blur = 14, 0, 8
    W2 = tw + 2 * (pad + blur)
    H2 = th + 2 * (pad + blur)
    ox = pad + blur - bb[0]
    oy = pad + blur - bb[1]

    # halo clair (centré, flouté) derrière le texte sombre
    hl = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    ImageDraw.Draw(hl).text((ox + off, oy + off), text, font=font, fill=HALO)
    hl = hl.filter(ImageFilter.GaussianBlur(blur))

    ov = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    ov.alpha_composite(hl)
    txt_layer = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    ImageDraw.Draw(txt_layer).text((ox, oy), text, font=font, fill=fill)
    ov.alpha_composite(txt_layer)
    return ov


def fade(t, t_in, t_out_start, t_out_end):
    if t < t_in:
        return 0.0
    if t < t_in + 0.5:
        return (t - t_in) / 0.5
    if t < t_out_start:
        return 1.0
    if t < t_out_end:
        return (t_out_end - t) / 0.5
    return 0.0


# (texte, police, taille, centre_y, couleur, t_in, t_out_start, t_out_end)
phases = [
    ("L'immobilité est un chemin, pas un arrêt.", F_BOLD, 46, 525, DARK, 0.5, 4.2, 4.7),
    ("Ce rouge-gorge mange des graines tombées au sol, naturellement.", F_BOLD, 30, 1250, DARK, 4.5, 10.2, 10.7),
    ("Pas d'appât, pas de ça.", F_BOLD, 30, 1300, DARK, 4.5, 10.2, 10.7),
    ("S'abonner — lien en bio", F_BOLD, 42, 1280, DARK, 10.8, 15.0, 15.0),
]

overlays = []
for text, font_path, size, cy, fill, *_ in phases:
    ov = text_overlay(text, font_path, size, fill)
    xx = (W - ov.width) // 2
    yy = cy - ov.height // 2
    overlays.append((ov, xx, yy))
    status = "OK" if ov.width <= W - 20 else "DEPASSE"
    print(f"  {status} largeur={ov.width}px centre_y={cy}  <- {text[:44]}")


def render_frame(t):
    frame = base_rgba.copy()
    for (ov, xx, yy), (_, _, _, _, _, t_in, t_out_s, t_out_e) in zip(overlays, phases):
        a = fade(t, t_in, t_out_s, t_out_e)
        if a <= 0:
            continue
        if a >= 1:
            frame.alpha_composite(ov, (xx, yy))
        else:
            o = ov.copy()
            o.putalpha(o.getchannel("A").point(lambda v: int(v * a)))
            frame.alpha_composite(o, (xx, yy))
    return frame.convert("RGB")


cmd = [
    "ffmpeg", "-y",
    "-f", "image2pipe", "-framerate", str(FPS), "-i", "-",
    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
    "-map", "0:v", "-map", "1:a",
    "-c:v", "libx264", "-profile:v", "high", "-crf", "20", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "128k", "-t", str(DUR), "-shortest",
    OUT,
]

p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for i in range(NF):
    frame = render_frame(i / FPS)
    buf = io.BytesIO()
    frame.save(buf, "JPEG", quality=90)
    p.stdin.write(buf.getvalue())
p.stdin.close()
rc = p.wait()

print("RENDU OK ->", OUT if rc == 0 else f"ERREUR rc={rc}")
