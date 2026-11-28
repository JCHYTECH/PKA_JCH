#!/usr/bin/env python3
"""
instagram_reel_ocr.py — Capture le contenu d'un reel Instagram public (caption + texte
incrusté à l'écran) SANS login, via yt-dlp + ffmpeg + tesseract.

Pipeline :
  1. yt-dlp : télécharge le reel (mp4 + audio) et récupère la caption (%(description)s)
  2. ffprobe : durée + résolution
  3. ffmpeg : extrait des frames à intervalle régulier (--fps, défaut 1 img/s)
  4. tesseract : OCR de chaque frame (texte incrusté)
  5. Rapport : fichier .md consolidé (métadonnées + caption + texte OCR dédupliqué)

Usage :
  python3 scripts/instagram_reel_ocr.py "<reel_url>" [--fps 1] [--scale 720] [--out DIR] [--keep]

Exemple :
  [M5] PYTHONDONTWRITEBYTECODE=1 python3 scripts/instagram_reel_ocr.py \
         "https://www.instagram.com/reel/DfR-gDxitna" --keep

Dépendances (M5, déjà installées) : yt-dlp, ffmpeg, tesseract.
Limites : contenu public uniquement ; les reels privés ou en DM sont inaccessibles.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parent.parent
DEFAULT_OUT = WORKSPACE / "tmp" / "instagram-reels"

REEL_RE = re.compile(r"(?:reel|p)/([A-Za-z0-9_-]{8,})")


def run(cmd, **kw):
    """Exécute une commande, renvoie stdout décodé (ou '' si KO)."""
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    except FileNotFoundError as e:
        sys.exit(f"[ERREUR] commande introuvable : {e}")
    return r.stdout


def extract_shortcode(url: str) -> str:
    m = REEL_RE.search(url)
    if not m:
        sys.exit(f"[ERREUR] impossible d'extraire le shortcode de : {url}")
    return m.group(1)


def download(url: str, workdir: Path) -> tuple[Path | None, str]:
    """Télécharge le reel et récupère la caption. Retourne (chemin_video, description)."""
    tmpl = str(workdir / "reel.%(ext)s")
    desc = run(
        ["yt-dlp", "--skip-download", "--no-warnings", "--print", "%(description)s", url],
        timeout=120,
    ).strip()
    out = run(
        ["yt-dlp", "-f", "bv*+ba/b", "-o", tmpl, "--no-playlist", "--no-warnings", url],
        timeout=300,
    )
    video = next(workdir.glob("reel.*"), None)
    if video and video.suffix not in (".mp4", ".mkv", ".webm", ".mov"):
        video = None
    return video, desc


def probe(video: Path) -> tuple[str, str]:
    dur_raw = run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(video)]
    ).strip()
    try:
        dur = f"{float(dur_raw):.1f}"
    except ValueError:
        dur = dur_raw
    res = run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height", "-of",
         "csv=p=0", str(video)]
    ).strip().rstrip(",").replace(",", "x")
    return dur, res


def extract_frames(video: Path, frames_dir: Path, fps: float, scale: int) -> list[Path]:
    frames_dir.mkdir(parents=True, exist_ok=True)
    run(
        ["ffmpeg", "-loglevel", "error", "-i", str(video),
         "-vf", f"fps={fps},scale={scale}:-1", str(frames_dir / "f_%03d.png")],
        timeout=300,
    )
    return sorted(frames_dir.glob("f_*.png"))


def ocr_frame(png: Path) -> str:
    return run(["tesseract", str(png), "stdout", "-l", "eng"], timeout=60).strip()


def dedupe_ocr(texts: dict[str, str]) -> list[str]:
    """Conserve l'ordre des frames mais dédoublonne les textes identiques consécutifs."""
    out, prev = [], None
    for name, txt in texts.items():
        if txt and txt != prev:
            out.append(f"### {name}\n{txt}")
            prev = txt
    return out


def build_report(url, shortcode, dur, res, desc, blocks, outdir: Path) -> Path:
    rep = outdir / f"{shortcode}.md"
    lines = [
        f"# Reel — {shortcode}",
        "",
        f"- **URL** : {url}",
        f"- **Durée** : {dur} s",
        f"- **Résolution** : {res}",
        "",
        "## Caption",
        "",
        desc if desc else "_aucune caption_",
        "",
        "## Texte incrusté (OCR frames)",
        "",
    ]
    if blocks:
        lines += blocks
    else:
        lines.append("_aucun texte détecté_")
    rep.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return rep


def main() -> int:
    ap = argparse.ArgumentParser(description="Capture reel Instagram → caption + OCR")
    ap.add_argument("urls", nargs="+", help="une ou plusieurs URL de reel")
    ap.add_argument("--fps", type=float, default=1.0, help="images/seconde extraites (défaut 1)")
    ap.add_argument("--scale", type=int, default=720, help="largeur max des frames (défaut 720)")
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT, help="dossier de sortie")
    ap.add_argument("--keep", action="store_true", help="conserver vidéo + frames")
    ap.add_argument("--fps-max", type=float, default=2.0,
                    help="si durée < 1/fps, extraire à fps-max pour ne rien rater")
    args = ap.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)

    for url in args.urls:
        shortcode = extract_shortcode(url)
        print(f"\n=== {shortcode} ===")
        workdir = Path(tempfile.mkdtemp(prefix="reel_", dir=args.out))

        video, desc = download(url, workdir)
        if not video:
            print(f"  [ERREUR] téléchargement échoué pour {url}")
            shutil.rmtree(workdir, ignore_errors=True)
            continue

        dur, res = probe(video)
        fps = args.fps
        if dur:
            try:
                d = float(dur)
                if d > 0 and (d * args.fps) < 2:
                    fps = max(2.0 / d, args.fps_max)  # garantir >=2 frames sur les reels courts
            except ValueError:
                pass

        frames = extract_frames(video, workdir / "frames", fps, args.scale)
        texts = {}
        for png in frames:
            texts[png.name] = ocr_frame(png)
        blocks = dedupe_ocr(texts)

        rep = build_report(url, shortcode, dur, res, desc, blocks, args.out)
        print(f"  durée={dur}s  résolution={res}  frames={len(frames)}  → {rep}")

        if args.keep:
            keep_dir = args.out / shortcode
            if keep_dir.exists():
                shutil.rmtree(keep_dir, ignore_errors=True)
            workdir.rename(keep_dir)
            print(f"  artefacts conservés dans {keep_dir}")
        else:
            shutil.rmtree(workdir, ignore_errors=True)

    return 0


if __name__ == "__main__":
    sys.exit(main())
