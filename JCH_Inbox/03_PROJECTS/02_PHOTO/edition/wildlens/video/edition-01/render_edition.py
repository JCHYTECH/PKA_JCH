#!/usr/bin/env python3

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import subprocess
import sys
import textwrap
import time
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

import yaml
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageStat

HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[6]
WORK = HERE / "work"
OUT = HERE / "renders"
FONTS = ROOT / "JCH_Inbox/03_PROJECTS/02_ARTEON/wildlens/video/fonts"
PACKAGE_PATH = HERE / "paquet-edition-01.yaml"
VOICE_DELAY = 0.35

IVOIRE = "#F8F5F0"
NOIR = "#0D0B09"
VERT = "#3D5A3E"
OCRE = "#C17F3A"
SABLE = "#E8E2DA"
GRIS = "#6B6560"
VERT_PALE = "#DDE4DB"


def run(cmd: list[str], label: str) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"{label}\n{result.stderr[-5000:]}")
    return result


def probe(path: Path) -> dict:
    result = run([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration:stream=index,codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels",
        "-of", "json", str(path),
    ], f"ffprobe {path.name}")
    return json.loads(result.stdout)


def duration(path: Path) -> float:
    return float(probe(path)["format"]["duration"])


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


@lru_cache(maxsize=128)
def font(role: str, size: int) -> ImageFont.FreeTypeFont:
    files = {
        "heading": "SpaceGrotesk-Variable.ttf",
        "body": "Lora-Variable.ttf",
        "italic": "Lora-Italic-Variable.ttf",
        "mono": "IBMPlexMono-Regular.ttf",
    }
    face = ImageFont.truetype(str(FONTS / files[role]), size=size)
    if role == "heading":
        try:
            face.set_variation_by_name("Bold")
        except (OSError, ValueError):
            pass
    return face


def wrap_pixels(draw: ImageDraw.ImageDraw, text: str, face: ImageFont.FreeTypeFont, width: int) -> list[str]:
    lines: list[str] = []
    for explicit in text.split("\n"):
        words = explicit.split()
        if not words:
            lines.append("")
            continue
        current = words[0]
        for word in words[1:]:
            candidate = f"{current} {word}"
            if draw.textlength(candidate, font=face) <= width:
                current = candidate
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def text_box(
    draw: ImageDraw.ImageDraw,
    text: str,
    x: int,
    y: int,
    width: int,
    height: int,
    size: int,
    color: str,
    role: str = "heading",
    spacing: float = 1.12,
) -> int:
    selected = size
    while selected >= 14:
        face = font(role, selected)
        lines = wrap_pixels(draw, text, face, width)
        line_height = int(selected * spacing)
        if len(lines) * line_height <= height:
            break
        selected -= 2
    face = font(role, selected)
    lines = wrap_pixels(draw, text, face, width)
    line_height = int(selected * spacing)
    for index, line in enumerate(lines):
        draw.text((x, y + index * line_height), line, font=face, fill=color)
    return y + len(lines) * line_height


def cover(image: Image.Image, size: tuple[int, int], focus: tuple[float, float] = (0.38, 0.5)) -> Image.Image:
    target_w, target_h = size
    scale = max(target_w / image.width, target_h / image.height)
    resized = image.resize((math.ceil(image.width * scale), math.ceil(image.height * scale)), Image.Resampling.LANCZOS)
    left = round((resized.width - target_w) * focus[0])
    top = round((resized.height - target_h) * focus[1])
    left = max(0, min(left, resized.width - target_w))
    top = max(0, min(top, resized.height - target_h))
    return resized.crop((left, top, left + target_w, top + target_h))


def brand(draw: ImageDraw.ImageDraw, eyebrow: str, width: int, dark: bool, vertical: bool) -> None:
    color = IVOIRE if dark else NOIR
    x, y = (64, 270) if vertical else (80, 58)
    size = 22 if vertical else 20
    draw.rectangle((x, y + 3, x + 8, y + size + 5), fill=VERT if not dark else OCRE)
    draw.text((x + 24, y), eyebrow, font=font("heading", size), fill=color)
    if not vertical:
        label = "ROUGH-CUT · NON VALIDÉ"
        face = font("mono", 14)
        label_width = draw.textlength(label, font=face)
        draw.text((width - 80 - label_width, 66), label, font=face, fill=GRIS if not dark else SABLE)


def photo_credit(draw: ImageDraw.ImageDraw, x: int, y: int, width: int, dark: bool = False) -> None:
    credit = "ROUGE-GORGE · © JC HAVAUX / ARTEON"
    draw.rectangle((x, y, x + width, y + 42), fill=NOIR if dark else IVOIRE)
    draw.text((x + 18, y + 11), credit, font=font("mono", 14), fill=IVOIRE if dark else NOIR)


def photo_layout(scene: dict, variant: dict, photo: Image.Image) -> Image.Image:
    w, h = variant["width"], variant["height"]
    vertical = variant["aspect_ratio"] == "9:16"
    closing = scene["layout"] == "photo_close"
    if vertical:
        image = cover(photo, (w, h), (0.36, 0.5)).convert("RGBA")
        overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        od.rectangle((0, 900, w, 1380), fill=(13, 11, 9, 232))
        image = Image.alpha_composite(image, overlay).convert("RGB")
        draw = ImageDraw.Draw(image)
        draw.rectangle((42, 244, 620, 326), fill=IVOIRE)
        brand(draw, scene["eyebrow"], w, False, True)
        photo_credit(draw, 42, 342, 610)
        text_box(draw, scene["title"], 64, 970, 952, 280, 60, IVOIRE)
        text_box(draw, scene["on_screen_text"], 64, 1260, 900, 100, 30, IVOIRE, "italic")
        return image
    image = Image.new("RGB", (w, h), IVOIRE)
    if closing:
        image = cover(photo, (w, h), (0.4, 0.5)).convert("RGBA")
        overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        od.rectangle((1030, 0, w, h), fill=(13, 11, 9, 238))
        image = Image.alpha_composite(image, overlay).convert("RGB")
        draw = ImageDraw.Draw(image)
        brand(draw, scene["eyebrow"], w, True, False)
        draw.rectangle((1030, 0, 1042, h), fill=VERT)
        text_box(draw, scene["title"], 1120, 260, 690, 430, 62, IVOIRE)
        text_box(draw, scene["on_screen_text"], 1120, 820, 650, 120, 27, IVOIRE, "italic")
        photo_credit(draw, 30, h - 72, 650)
        return image
    panel_w = 700
    image.paste(cover(photo, (w - panel_w, h), (0.35, 0.5)), (panel_w, 0))
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 16, h), fill=VERT)
    brand(draw, scene["eyebrow"], w, False, False)
    text_box(draw, scene["title"], 80, 300, 530, 360, 72, NOIR)
    draw.rectangle((80, 710, 190, 720), fill=VERT)
    text_box(draw, scene["on_screen_text"], 80, 770, 500, 180, 32, NOIR, "italic")
    photo_credit(draw, panel_w + 26, h - 62, w - panel_w - 52)
    return image


def two_paths_layout(scene: dict, variant: dict) -> Image.Image:
    w, h = variant["width"], variant["height"]
    vertical = variant["aspect_ratio"] == "9:16"
    image = Image.new("RGB", (w, h), IVOIRE)
    draw = ImageDraw.Draw(image)
    brand(draw, scene["eyebrow"], w, False, vertical)
    if vertical:
        text_box(draw, scene["title"], 64, 390, 950, 260, 60, NOIR)
        cards = [(64, 735, 1016, 955), (64, 1040, 1016, 1260)]
        labels = [("GRAINES OFFERTES", "Intervention du photographe"), ("GRAINES DÉJÀ LÀ", "Attente sans intervention")]
        for index, (box, label) in enumerate(zip(cards, labels)):
            draw.rectangle(box, fill=SABLE if index == 0 else VERT_PALE)
            draw.rectangle((box[0], box[1], box[0] + 12, box[3]), fill=OCRE if index == 0 else VERT)
            draw.text((box[0] + 46, box[1] + 40), label[0], font=font("heading", 34), fill=NOIR)
            draw.text((box[0] + 46, box[1] + 116), label[1], font=font("body", 27), fill=NOIR)
        draw.line((540, 960, 540, 1032), fill=VERT, width=8)
        draw.polygon(((522, 1014), (558, 1014), (540, 1038)), fill=VERT)
        return image
    text_box(draw, scene["title"], 100, 160, 1500, 210, 68, NOIR)
    boxes = [(100, 440, 900, 745), (1020, 440, 1820, 745)]
    labels = [("GRAINES OFFERTES", "Appâter · faire venir · déclencher"), ("GRAINES DÉJÀ LÀ", "Observer · attendre · ne pas intervenir")]
    for index, (box, label) in enumerate(zip(boxes, labels)):
        draw.rectangle(box, fill=SABLE if index == 0 else VERT_PALE)
        draw.rectangle((box[0], box[1], box[0] + 16, box[3]), fill=OCRE if index == 0 else VERT)
        draw.text((box[0] + 54, box[1] + 62), label[0], font=font("heading", 38), fill=NOIR)
        draw.text((box[0] + 54, box[1] + 158), label[1], font=font("body", 29), fill=NOIR)
        draw.text((box[0] + 54, box[1] + 226), "OISEAU · NOURRITURE · SOL BLANC", font=font("mono", 18), fill=GRIS)
    draw.line((905, 590, 1005, 590), fill=VERT, width=8)
    draw.text((922, 548), "=", font=font("heading", 48), fill=VERT)
    text_box(draw, scene["on_screen_text"], 100, 865, 1650, 100, 31, NOIR, "italic")
    return image


def truth_layout(scene: dict, variant: dict) -> Image.Image:
    w, h = variant["width"], variant["height"]
    vertical = variant["aspect_ratio"] == "9:16"
    image = Image.new("RGB", (w, h), NOIR)
    draw = ImageDraw.Draw(image)
    brand(draw, scene["eyebrow"], w, True, vertical)
    if vertical:
        draw.rectangle((64, 420, 210, 434), fill=OCRE)
        text_box(draw, scene["title"], 64, 500, 950, 420, 78, IVOIRE)
        text_box(draw, scene["on_screen_text"], 64, 1070, 900, 210, 35, IVOIRE, "italic")
        return image
    draw.rectangle((100, 240, 300, 254), fill=OCRE)
    text_box(draw, scene["title"], 100, 320, 1700, 350, 98, IVOIRE)
    text_box(draw, scene["on_screen_text"], 100, 800, 1600, 120, 36, IVOIRE, "italic")
    return image


def fire_layout(scene: dict, variant: dict) -> Image.Image:
    w, h = variant["width"], variant["height"]
    image = Image.new("RGB", (w, h), NOIR)
    draw = ImageDraw.Draw(image)
    brand(draw, scene["eyebrow"], w, True, False)
    text_box(draw, scene["title"], 100, 160, 850, 220, 72, IVOIRE)
    draw.text((1260, 205), "12.07.2026", font=font("mono", 34), fill=OCRE)
    draw.text((100, 450), "≈ 2 000 ha", font=font("heading", 104), fill=OCRE)
    draw.text((100, 620), "> 1 000 personnes mobilisées", font=font("heading", 43), fill=IVOIRE)
    text_box(draw, scene["on_screen_text"], 100, 790, 1600, 100, 29, IVOIRE, "italic")
    for index in range(18):
        x = 60 + index * 108
        top = 910 + (index % 4) * 18
        draw.line((x, 1040, x + 20, top), fill=GRIS, width=5)
        draw.line((x + 20, top + 28, x - 22, top + 62), fill=GRIS, width=4)
    return image


def contests_layout(scene: dict, variant: dict) -> Image.Image:
    w, h = variant["width"], variant["height"]
    image = Image.new("RGB", (w, h), IVOIRE)
    draw = ImageDraw.Draw(image)
    brand(draw, scene["eyebrow"], w, False, False)
    text_box(draw, scene["title"], 100, 155, 1600, 220, 66, NOIR)
    cards = [
        ("01", "HASSELBLAD", "Finaliste retiré"),
        ("02", "GARDEN FOR WILDLIFE", "Grand prix disqualifié"),
        ("03", "TOKINA", "Gagnant retiré"),
        ("04", "NIKON", "Vidéo disqualifiée"),
    ]
    for index, (number, name, event) in enumerate(cards):
        x = 100 + index * 445
        draw.rectangle((x, 460, x + 405, 735), fill=SABLE if index % 2 == 0 else VERT_PALE)
        draw.text((x + 28, 488), number, font=font("mono", 22), fill=OCRE)
        text_box(draw, name, x + 28, 545, 350, 70, 27, NOIR)
        text_box(draw, event, x + 28, 640, 340, 70, 24, NOIR, "body")
    text_box(draw, scene["on_screen_text"], 100, 845, 1650, 100, 29, VERT, "mono")
    return image


def raw_layout(scene: dict, variant: dict) -> Image.Image:
    w, h = variant["width"], variant["height"]
    image = Image.new("RGB", (w, h), IVOIRE)
    draw = ImageDraw.Draw(image)
    brand(draw, scene["eyebrow"], w, False, False)
    text_box(draw, scene["title"], 100, 145, 1200, 290, 62, NOIR)
    labels = [("01", "CAPTEUR"), ("02", "FICHIER\nORIGINAL"), ("03", "EXPORT"), ("04", "IMAGE\nPUBLIÉE")]
    for index, (number, label) in enumerate(labels):
        x = 100 + index * 450
        draw.rectangle((x, 540, x + 350, 760), fill=VERT_PALE if index == 1 else SABLE)
        draw.text((x + 24, 562), number, font=font("mono", 19), fill=OCRE)
        text_box(draw, label, x + 24, 625, 300, 110, 30, NOIR)
        if index < 3:
            draw.line((x + 355, 650, x + 435, 650), fill=VERT, width=6)
            draw.polygon(((x + 420, 636), (x + 420, 664), (x + 440, 650)), fill=VERT)
    text_box(draw, scene["on_screen_text"], 100, 870, 1700, 80, 22, GRIS, "mono")
    return image


def credentials_layout(scene: dict, variant: dict) -> Image.Image:
    w, h = variant["width"], variant["height"]
    image = Image.new("RGB", (w, h), SABLE)
    draw = ImageDraw.Draw(image)
    brand(draw, scene["eyebrow"], w, False, False)
    text_box(draw, scene["title"], 100, 165, 1500, 220, 78, NOIR)
    labels = ["CAPTURE", "TRANSFORMATIONS", "EXPORT"]
    for index, label in enumerate(labels):
        x = 120 + index * 600
        draw.rectangle((x, 500, x + 470, 680), fill=IVOIRE)
        draw.rectangle((x, 500, x + 12, 680), fill=VERT)
        draw.text((x + 42, 530), f"0{index + 1}", font=font("mono", 20), fill=OCRE)
        text_box(draw, label, x + 42, 590, 400, 60, 28, NOIR)
        if index < 2:
            draw.line((x + 478, 590, x + 580, 590), fill=VERT, width=6)
    draw.text((120, 760), "HISTORIQUE SIGNÉ · PROVENANCE ACCESSIBLE", font=font("heading", 34), fill=VERT)
    text_box(draw, scene["on_screen_text"], 120, 875, 1660, 70, 20, GRIS, "mono")
    return image


def render_design(scene: dict, variant: dict, photo: Image.Image) -> Image.Image:
    if scene["layout"] in {"photo_title", "photo_close"}:
        return photo_layout(scene, variant, photo)
    if scene["layout"] == "two_paths":
        return two_paths_layout(scene, variant)
    if scene["layout"] == "truth":
        return truth_layout(scene, variant)
    if scene["layout"] == "fire_data":
        return fire_layout(scene, variant)
    if scene["layout"] == "contests":
        return contests_layout(scene, variant)
    if scene["layout"] == "raw_flow":
        return raw_layout(scene, variant)
    if scene["layout"] == "credentials":
        return credentials_layout(scene, variant)
    raise ValueError(f"Gabarit inconnu : {scene['layout']}")


def contact_sheet(variant: dict, scenes: list[dict], paths: dict[str, Path], destination: Path) -> None:
    vertical = variant["aspect_ratio"] == "9:16"
    thumb = (270, 480) if vertical else (640, 360)
    columns = 3 if vertical else 2
    rows = math.ceil(len(scenes) / columns)
    sheet = Image.new("RGB", (columns * (thumb[0] + 30) + 30, rows * (thumb[1] + 70) + 30), SABLE)
    draw = ImageDraw.Draw(sheet)
    for index, scene in enumerate(scenes):
        col, row = index % columns, index // columns
        x = 30 + col * (thumb[0] + 30)
        y = 30 + row * (thumb[1] + 70)
        image = Image.open(paths[scene["id"]]).convert("RGB")
        image.thumbnail(thumb, Image.Resampling.LANCZOS)
        sheet.paste(image, (x, y))
        draw.text((x, y + thumb[1] + 14), scene["id"], font=font("mono", 17), fill=NOIR)
    sheet.save(destination, quality=92)


def speech_text(scene: dict) -> str:
    return scene.get("speech_narration") or scene["narration"]


def voice_request(scene: dict, package: dict) -> tuple[Path, dict, str]:
    sys.path.insert(0, str(ROOT / "scripts"))
    from generate_vo import DEFAULT_VOICE
    from tts_elevenlabs import MODEL

    voice = package["audio"]["voice"]
    if voice["model"] != MODEL:
        raise ValueError(f"Le modèle {voice['model']} demande une adaptation de scripts/tts_elevenlabs.py")
    request = {
        "text": speech_text(scene),
        "voice_id": DEFAULT_VOICE,
        "model": MODEL,
        "speed": float(voice["speed"]),
    }
    serialized = json.dumps(request, ensure_ascii=False, sort_keys=True)
    cache_key = hashlib.sha256(serialized.encode("utf-8")).hexdigest()
    return WORK / "voice" / f"{scene['id']}.mp3", request, cache_key


def synthesize_voice(scene: dict, package: dict, allow_generate: bool = True) -> Path:
    destination, request, cache_key = voice_request(scene, package)
    from tts_elevenlabs import synth
    metadata = destination.with_suffix(".json")
    text_hash = hashlib.sha256(request["text"].encode("utf-8")).hexdigest()
    if destination.exists() and metadata.exists():
        record = json.loads(metadata.read_text(encoding="utf-8"))
        voice = package["audio"]["voice"]
        legacy_matches = (
            record.get("cache_key_sha256") is None
            and record.get("text_sha256") == text_hash
            and record.get("provider") == voice["provider"]
            and record.get("voice") == voice["voice_name"]
            and record.get("model") == request["model"]
            and float(record.get("speed", -1)) == request["speed"]
            and voice["voice_id_local_reference"] == "existing_generate_vo_default"
        )
        if record.get("cache_key_sha256") == cache_key or legacy_matches:
            if legacy_matches:
                record.update({"cache_key_sha256": cache_key, "voice_id": request["voice_id"]})
                metadata.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            return destination
    if not allow_generate:
        raise FileNotFoundError(f"Voix absente ou paramètres modifiés pour {scene['id']} ; relancer sans --skip-tts")
    destination.parent.mkdir(parents=True, exist_ok=True)
    print(f"Voix {scene['id']} · {len(request['text'].split())} mots", flush=True)
    if not synth(request["text"], request["voice_id"], destination, speed=request["speed"]):
        raise RuntimeError(f"Échec ElevenLabs pour {scene['id']}")
    metadata.write_text(json.dumps({
        "text_sha256": text_hash,
        "cache_key_sha256": cache_key,
        "provider": package["audio"]["voice"]["provider"],
        "voice": package["audio"]["voice"]["voice_name"],
        "voice_id": request["voice_id"],
        "model": request["model"],
        "speed": request["speed"],
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return destination


def balanced_caption_sentence(sentence: str, maximum: int) -> list[str]:
    words = sentence.split()
    if not words:
        return []
    if len(sentence) <= maximum:
        return [sentence]
    for part_count in range(2, len(words) + 1):
        target = len(sentence) / part_count
        states = {0: (0.0, [])}
        for _ in range(part_count):
            next_states = {}
            for start, (cost, chunks) in states.items():
                for end in range(start + 1, len(words) + 1):
                    if end < len(words) and len(words) - end < 4:
                        continue
                    chunk = " ".join(words[start:end])
                    if len(chunk) > maximum:
                        break
                    penalty = 0.0 if end == len(words) or re.search(r"[,;:][»”’\"')\]]*$", words[end - 1]) else (maximum * 0.22) ** 2
                    candidate = (cost + (len(chunk) - target) ** 2 + penalty, chunks + [chunk])
                    if end not in next_states or candidate[0] < next_states[end][0]:
                        next_states[end] = candidate
            states = next_states
        if len(words) in states:
            return states[len(words)][1]
    raise ValueError(f"Impossible de découper ce sous-titre sans couper un mot : {sentence}")


def caption_chunks(text: str, maximum: int) -> list[str]:
    chunks: list[str] = []
    for sentence in re.split(r"(?<=[.!?])\s+", text.strip()):
        chunks.extend(balanced_caption_sentence(sentence, maximum))
    return chunks


def srt_time(seconds: float) -> str:
    milliseconds = max(0, round(seconds * 1000))
    hours, milliseconds = divmod(milliseconds, 3_600_000)
    minutes, milliseconds = divmod(milliseconds, 60_000)
    secs, milliseconds = divmod(milliseconds, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{milliseconds:03d}"


def make_subtitles(scenes: list[dict], voice_durations: dict[str, float], pads: dict[str, float], vertical: bool, destination: Path) -> int:
    maximum = 56 if vertical else 86
    line_width = 28 if vertical else 43
    offset = 0.0
    index = 1
    blocks: list[str] = []
    for scene in scenes:
        chunks = caption_chunks(scene["narration"], maximum)
        weights = [max(1, len(chunk.split())) for chunk in chunks]
        total_weight = sum(weights)
        cursor = offset + VOICE_DELAY
        for chunk, weight in zip(chunks, weights):
            cue_duration = voice_durations[scene["id"]] * weight / total_weight
            end = cursor + cue_duration
            caption = "\n".join(textwrap.wrap(chunk, width=line_width, break_long_words=False, break_on_hyphens=False))
            blocks.append(f"{index}\n{srt_time(cursor)} --> {srt_time(end)}\n{caption}\n")
            index += 1
            cursor = end
        offset += VOICE_DELAY + voice_durations[scene["id"]] + pads[scene["id"]]
    destination.write_text("\n".join(blocks), encoding="utf-8")
    return index - 1


def render_caption_overlays(subtitle_path: Path, variant: dict, directory: Path) -> list[dict]:
    directory.mkdir(parents=True, exist_ok=True)
    vertical = variant["aspect_ratio"] == "9:16"
    face = font("body", 38 if vertical else 36)
    bottom = 1470 if vertical else variant["height"] - 64
    width = variant["width"]
    maximum = int(width * 0.84)
    safe = variant.get("safe_areas", {"text_top_y": 0, "text_bottom_y": variant["height"]})
    overlays: list[dict] = []
    for index, cue in enumerate(parse_subtitles(subtitle_path), start=1):
        image = Image.new("RGBA", (width, variant["height"]), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        lines = [line for source_line in cue["text"].splitlines() for line in wrap_pixels(draw, source_line, face, maximum)]
        line_height = 50 if vertical else 47
        box_width = math.ceil(max(draw.textlength(line, font=face) for line in lines)) + 48
        box_height = len(lines) * line_height + 32
        left = (width - box_width) // 2
        top = bottom - box_height
        bounds = [left, top, left + box_width, bottom]
        if not (0 <= left and bounds[2] <= width and safe["text_top_y"] <= top and bottom <= safe["text_bottom_y"]):
            raise ValueError(f"Sous-titre hors zone sûre pour {variant['id']} · cue {index} · {bounds}")
        draw.rectangle(bounds, fill=(13, 11, 9, 190))
        for line_index, line in enumerate(lines):
            text_width = draw.textlength(line, font=face)
            draw.text(((width - text_width) / 2, top + 16 + line_index * line_height), line, font=face, fill=IVOIRE)
        destination = directory / f"caption-{index:03d}.png"
        image.save(destination)
        overlays.append({"path": destination, "start": cue["start"], "end": cue["end"], "bounds": bounds})
    return overlays


def parse_subtitles(subtitle_path: Path) -> list[dict]:
    cues = []
    for block in re.split(r"\n\s*\n", subtitle_path.read_text(encoding="utf-8").strip()):
        lines = block.splitlines()
        if len(lines) < 3:
            raise ValueError(f"SRT invalide : {subtitle_path} · {block[:100]}")
        match = re.fullmatch(r"(\d{2}):(\d{2}):(\d{2}),(\d{3}) --> (\d{2}):(\d{2}):(\d{2}),(\d{3})", lines[1])
        if not lines[0].isdigit() or not match:
            raise ValueError(f"SRT invalide : {subtitle_path} · {block[:100]}")
        values = [int(value) for value in match.groups()]
        start = values[0] * 3600 + values[1] * 60 + values[2] + values[3] / 1000
        end = values[4] * 3600 + values[5] * 60 + values[6] + values[7] / 1000
        cues.append({"index": int(lines[0]), "start": start, "end": end, "text": "\n".join(lines[2:])})
    return cues


def make_transcript(variants_data: dict, destination: Path) -> None:
    lines = [
        "# WildLens #1 — Transcript du rough-cut FR",
        "",
        "> Transcript issu du script de narration. Sous-titres calés sur les durées audio par pondération des mots ; réécoute humaine encore requise.",
        "",
    ]
    for variant_id, data in variants_data.items():
        lines += [f"## {variant_id}", ""]
        for scene in data["scenes"]:
            lines += [f"### {scene['id']}", "", scene["narration"], ""]
    destination.write_text("\n".join(lines), encoding="utf-8")


def ensure_ambience(total: float, variant: dict, package: dict) -> Path:
    asset = next(item for item in package["assets"] if item["id"] == variant["music_asset_id"])
    destination = ROOT / asset["path"]
    if destination.exists() and abs(duration(destination) - total) <= 0.05:
        return destination
    fade_duration = float(package["audio"]["music"]["fade_out_seconds"])
    fade_start = max(0.0, total - fade_duration)
    source = f"anoisesrc=color=pink:amplitude=0.06:sample_rate=48000:duration={total:.3f}"
    filters = f"highpass=f=80,lowpass=f=550,volume=0.055,afade=t=in:st=0:d=1.5,afade=t=out:st={fade_start:.3f}:d={fade_duration:.3f}"
    destination.parent.mkdir(parents=True, exist_ok=True)
    run(["ffmpeg", "-y", "-f", "lavfi", "-i", source, "-af", filters, "-ac", "1", "-c:a", "pcm_s16le", str(destination)], f"Création de l'ambiance {variant['id']}")
    return destination


def render_variant(variant: dict, scenes: list[dict], package: dict, design_paths: dict[str, Path], skip_tts: bool) -> dict:
    started = time.perf_counter()
    timings: dict[str, float] = {}
    variant_dir = WORK / variant["id"]
    variant_dir.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)

    stage = time.perf_counter()
    voices = {scene["id"]: synthesize_voice(scene, package, allow_generate=not skip_tts) for scene in scenes}
    timings["voice_seconds"] = time.perf_counter() - stage

    voice_durations = {scene["id"]: duration(voices[scene["id"]]) for scene in scenes}
    pads = {scene["id"]: float(scene.get("pad_after_seconds", 0.5)) for scene in scenes}
    vertical = variant["aspect_ratio"] == "9:16"
    subtitle_path = ROOT / variant["subtitles_path"]
    cue_count = make_subtitles(scenes, voice_durations, pads, vertical, subtitle_path)

    stage = time.perf_counter()
    segments: list[Path] = []
    for scene in scenes:
        total = VOICE_DELAY + voice_durations[scene["id"]] + pads[scene["id"]]
        frames = math.ceil(total * variant["fps"])
        segment = variant_dir / f"{scene['id']}.mp4"
        vf = f"scale={variant['width']}:{variant['height']},fps={variant['fps']},format=yuv420p,setsar=1"
        if scene["layout"] in {"photo_title", "photo_close"}:
            vf = (
                f"zoompan=z='min(zoom+0.000015,1.015)':d={frames}:"
                f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
                f"s={variant['width']}x{variant['height']}:fps={variant['fps']},format=yuv420p,setsar=1"
            )
        audio_filter = f"aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,adelay={round(VOICE_DELAY * 1000)}:all=1,apad"
        image_input = ["-i", str(design_paths[scene["id"]])] if scene["layout"] in {"photo_title", "photo_close"} else ["-loop", "1", "-framerate", str(variant["fps"]), "-i", str(design_paths[scene["id"]])]
        run([
            "ffmpeg", "-y", *image_input, "-i", str(voices[scene["id"]]),
            "-filter_complex", f"[0:v]{vf}[v];[1:a]{audio_filter}[a]",
            "-map", "[v]", "-map", "[a]", "-frames:v", str(frames), "-t", f"{total:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", str(segment),
        ], f"Rendu {scene['id']}")
        segments.append(segment)
    timings["scene_render_seconds"] = time.perf_counter() - stage

    concat_list = variant_dir / "concat.txt"
    concat_list.write_text("".join(f"file '{segment.as_posix()}'\n" for segment in segments), encoding="utf-8")
    assembled = variant_dir / "assembled.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list), "-c", "copy", str(assembled)], f"Assemblage {variant['id']}")
    total = duration(assembled)
    ambience = ensure_ambience(total, variant, package)

    stage = time.perf_counter()
    output = ROOT / variant["output_path"]
    output.parent.mkdir(parents=True, exist_ok=True)
    overlays = render_caption_overlays(subtitle_path, variant, variant_dir / "captions")
    caption_inputs = []
    for caption in overlays:
        caption_duration = caption["end"] - caption["start"] + 1 / variant["fps"]
        caption_inputs += ["-loop", "1", "-framerate", str(variant["fps"]), "-t", f"{caption_duration:.3f}", "-i", str(caption["path"])]
    video_filters = []
    previous = "0:v"
    for index, caption in enumerate(overlays):
        label = f"caption_{index}"
        video_filters.append(f"[{index + 2}:v]setpts=PTS-STARTPTS+{caption['start']:.3f}/TB[caption_input_{index}]")
        video_filters.append(f"[{previous}][caption_input_{index}]overlay=0:0:eof_action=pass:enable='between(t,{caption['start']:.3f},{caption['end']:.3f})'[{label}]")
        previous = label
    video_filters.append(f"[{previous}]null[v]")
    video_filters += [
        "[0:a]aresample=48000[voice]",
        f"[1:a]atrim=0:{total:.3f},aformat=sample_fmts=fltp:channel_layouts=stereo[bed]",
        "[voice][bed]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[a]",
    ]
    filters = ";".join(video_filters)
    run([
        "ffmpeg", "-y", "-i", str(assembled), "-i", str(ambience), *caption_inputs,
        "-filter_complex", filters, "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(output),
    ], f"Master final {variant['id']}")
    timings["mix_and_subtitles_seconds"] = time.perf_counter() - stage
    timings["total_seconds"] = time.perf_counter() - started
    return {
        "variant": variant,
        "output": output,
        "subtitle_path": subtitle_path,
        "cue_count": cue_count,
        "voice_durations": voice_durations,
        "timings": timings,
        "scenes": scenes,
        "caption_overlays": overlays,
        "ambience": ambience,
        "assembled": assembled,
    }


def loudness(path: Path) -> dict:
    result = run(["ffmpeg", "-hide_banner", "-i", str(path), "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-"], f"Mesure EBU R128 {path.name}")
    integrated = re.findall(r"I:\s*(-?\d+(?:\.\d+)?) LUFS", result.stderr)
    peaks = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?) dBFS", result.stderr)
    return {
        "integrated_lufs": float(integrated[-1]) if integrated else None,
        "true_peak_dbtp": float(peaks[-1]) if peaks else None,
        "measurement": "EBU R128 via FFmpeg ebur128=peak=true",
    }


def sampled_caption_visibility(output: Path, assembled: Path, overlays: list[dict]) -> dict:
    samples = []
    for index in sorted({0, len(overlays) // 2, len(overlays) - 1}):
        caption = overlays[index]
        left, top, right, bottom = caption["bounds"]
        width, height = right - left, bottom - top
        midpoint = (caption["start"] + caption["end"]) / 2
        frames = []
        for source in (assembled, output):
            completed = subprocess.run([
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{midpoint:.3f}", "-i", str(source),
                "-map", "0:v:0", "-frames:v", "1", "-vf", f"crop={width}:{height}:{left}:{top}:exact=1",
                "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1",
            ], capture_output=True)
            expected_bytes = width * height * 3
            if completed.returncode or len(completed.stdout) != expected_bytes:
                raise RuntimeError(f"Contrôle pixels impossible pour {source} à {midpoint:.3f}s : {len(completed.stdout)} octets reçus, {expected_bytes} attendus ; {completed.stderr.decode(errors='replace')[-1000:]}")
            frames.append(Image.frombytes("RGB", (width, height), completed.stdout))
        difference = ImageStat.Stat(ImageChops.difference(frames[0], frames[1])).mean
        samples.append({
            "cue": index + 1,
            "midpoint_seconds": round(midpoint, 3),
            "mean_absolute_pixel_difference": round(sum(difference) / len(difference), 3),
        })
    return {
        "method": "mean_absolute_rgb_difference_final_vs_assembled_at_caption_box_first_middle_last_cue_not_ocr",
        "minimum_mean_difference_threshold": 2.0,
        "samples": samples,
        "pass": all(sample["mean_absolute_pixel_difference"] >= 2.0 for sample in samples),
    }


def validate_result(result: dict) -> dict:
    variant = result["variant"]
    output = result["output"]
    media = probe(output)
    video = next(stream for stream in media["streams"] if stream["codec_type"] == "video")
    audio = next(stream for stream in media["streams"] if stream["codec_type"] == "audio")
    measured_duration = float(media["format"]["duration"])
    fps_numerator, fps_denominator = video["r_frame_rate"].split("/")
    fps = float(fps_numerator) / float(fps_denominator)
    decode = subprocess.run(["ffmpeg", "-v", "error", "-i", str(output), "-f", "null", "-"], capture_output=True, text=True)
    sound = loudness(output)
    cues = parse_subtitles(result["subtitle_path"])
    cue_durations = [cue["end"] - cue["start"] for cue in cues]
    short_cues = [cue["index"] for cue, cue_duration in zip(cues, cue_durations) if cue_duration < 1.0]
    monotonic = all(cue["end"] > cue["start"] for cue in cues) and all(
        later["start"] + 0.001 >= earlier["end"] for earlier, later in zip(cues, cues[1:])
    )
    normalize = lambda text: re.sub(r"\s+", " ", text).strip()
    expected_narration = normalize(" ".join(scene["narration"] for scene in result["scenes"]))
    captioned_narration = normalize(" ".join(cue["text"] for cue in cues))
    safe = variant.get("safe_areas", {"text_top_y": 0, "text_bottom_y": variant["height"]})
    caption_boxes_safe = all(
        0 <= caption["bounds"][0] <= caption["bounds"][2] <= variant["width"]
        and safe["text_top_y"] <= caption["bounds"][1] < caption["bounds"][3] <= safe["text_bottom_y"]
        for caption in result["caption_overlays"]
    )
    ambience_duration = duration(result["ambience"])
    caption_visibility = sampled_caption_visibility(output, result["assembled"], result["caption_overlays"])
    checks = {
        "dimensions_match": video["width"] == variant["width"] and video["height"] == variant["height"],
        "fps_match": abs(fps - variant["fps"]) < 0.001,
        "duration_within_internal_target": measured_duration <= variant["target_duration_seconds"] + 1.0,
        "audio_stream_present": True,
        "audio_48khz": int(audio["sample_rate"]) == 48000,
        "full_decode_without_error": decode.returncode == 0 and not decode.stderr.strip(),
        "subtitle_cues_present": result["cue_count"] > 0,
        "subtitle_cues_monotonic": monotonic,
        "subtitle_last_cue_within_video": bool(cues) and cues[-1]["end"] <= measured_duration,
        "subtitle_narration_coverage": captioned_narration == expected_narration,
        "subtitle_overlay_count_matches": len(cues) == len(result["caption_overlays"]),
        "subtitle_boxes_within_safe_areas": caption_boxes_safe,
        "sampled_burned_captions_visible": caption_visibility["pass"],
        "ambience_duration_matches_variant": abs(ambience_duration - measured_duration) <= 0.1,
        "loudness_measured": sound["integrated_lufs"] is not None and sound["true_peak_dbtp"] is not None,
        "true_peak_at_or_below_minus_1": sound["true_peak_dbtp"] is not None and sound["true_peak_dbtp"] <= -1.0,
    }
    return {
        "variant_id": variant["id"],
        "output_path": variant["output_path"],
        "output_sha256": sha256(output),
        "duration_seconds": round(measured_duration, 3),
        "width": video["width"],
        "height": video["height"],
        "fps": fps,
        "video_codec": video["codec_name"],
        "audio_codec": audio["codec_name"],
        "audio_sample_rate_hz": int(audio["sample_rate"]),
        "audio_channels": audio["channels"],
        "subtitle_path": variant["subtitles_path"],
        "subtitle_cue_count": result["cue_count"],
        "subtitle_minimum_duration_seconds": round(min(cue_durations), 3) if cue_durations else None,
        "subtitle_short_cue_alert_threshold_seconds": 1.0,
        "subtitle_short_cue_indices": short_cues,
        "subtitle_timing_method": "script_text_weighted_by_words_per_scene_not_human_proofread",
        "subtitle_narration_sha256": hashlib.sha256(captioned_narration.encode("utf-8")).hexdigest(),
        "subtitle_caption_boxes": [{"cue": index, "bounds": caption["bounds"]} for index, caption in enumerate(result["caption_overlays"], start=1)],
        "caption_pixel_visibility": caption_visibility,
        "ambience_path": result["ambience"].relative_to(ROOT).as_posix(),
        "ambience_sha256": sha256(result["ambience"]),
        "ambience_duration_seconds": round(ambience_duration, 3),
        "loudness": sound,
        "render_timings_seconds": {key: round(value, 3) for key, value in result["timings"].items()},
        "checks": checks,
        "technical_roughcut_pass": all(checks.values()),
        "publication_ready": False,
        "human_checks_pending": ["narration_listening", "captions_proofreading", "facts_and_rights_review", "jc_final_approval"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Rendu du pilote vidéo WildLens édition #1")
    parser.add_argument("--design-only", action="store_true", help="Produire seulement les planches graphiques")
    parser.add_argument("--skip-tts", action="store_true", help="Réutiliser les voix déjà générées")
    args = parser.parse_args()

    package = yaml.safe_load(PACKAGE_PATH.read_text(encoding="utf-8"))
    assets = {asset["id"]: asset for asset in package["assets"]}
    photo_path = ROOT / assets["photo-rouge-gorge"]["path"]
    if sha256(photo_path) != assets["photo-rouge-gorge"]["checksum_sha256"]:
        raise ValueError(f"Empreinte de la photo source différente du paquet : {photo_path}")
    photo = Image.open(photo_path).convert("RGB")
    scenes_by_variant: dict[str, list[dict]] = {}
    for variant in package["variants"]:
        scenes_by_variant[variant["id"]] = [scene for scene in package["scenes"] if scene["id"] in variant["scene_ids"]]
        if len(scenes_by_variant[variant["id"]]) != len(variant["scene_ids"]):
            raise ValueError(f"Scènes manquantes pour {variant['id']}")

    design_paths: dict[str, Path] = {}
    for variant in package["variants"]:
        design_dir = WORK / "design" / variant["id"]
        design_dir.mkdir(parents=True, exist_ok=True)
        for scene in scenes_by_variant[variant["id"]]:
            destination = design_dir / f"{scene['id']}.png"
            render_design(scene, variant, photo).save(destination)
            design_paths[scene["id"]] = destination
        contact_sheet(variant, scenes_by_variant[variant["id"]], design_paths, HERE / f"apercu-{variant['id']}.jpg")
    print(f"Planches graphiques → {WORK / 'design'}", flush=True)
    if args.design_only:
        return 0

    started = time.perf_counter()
    results = [render_variant(variant, scenes_by_variant[variant["id"]], package, design_paths, args.skip_tts) for variant in package["variants"]]
    make_transcript({result["variant"]["id"]: result for result in results}, HERE / "transcript-FR.md")
    all_asset_paths_exist = all((ROOT / asset["path"]).is_file() for asset in package["assets"])
    if not all_asset_paths_exist:
        raise FileNotFoundError("Un ou plusieurs chemins d'assets du paquet sont absents")
    for asset in package["assets"]:
        asset_path = ROOT / asset["path"]
        measured_hash = sha256(asset_path)
        if asset.get("checksum_sha256") and asset["checksum_sha256"] != measured_hash and asset.get("origin") != "procedural_original":
            raise ValueError(f"Empreinte modifiée pour {asset['id']} : {asset_path}")
        asset["checksum_sha256"] = measured_hash
    all_music_asset_ids_resolve = all(
        scene.get("music_asset_id") in assets for scene in package["scenes"]
    ) and all(variant.get("music_asset_id") in assets for variant in package["variants"])
    reports = [validate_result(result) for result in results]
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_sha256": package["source"]["source_hash_sha256"],
        "renderer_sha256": sha256(Path(__file__).resolve()),
        "source_hash_matches": sha256(ROOT / package["source"]["canonical_path"]) == package["source"]["source_hash_sha256"],
        "all_scene_asset_ids_resolve": all(asset_id in assets for scene in package["scenes"] for asset_id in scene["visual_asset_ids"]),
        "all_music_asset_ids_resolve": all_music_asset_ids_resolve,
        "all_asset_paths_exist": all_asset_paths_exist,
        "asset_checksums_sha256": {asset["id"]: asset["checksum_sha256"] for asset in package["assets"]},
        "all_assets_have_rights_records": all(bool(asset.get("rights")) for asset in package["assets"]),
        "font_files_present": all((FONTS / name).exists() for name in ["SpaceGrotesk-Variable.ttf", "Lora-Variable.ttf", "Lora-Italic-Variable.ttf", "IBMPlexMono-Regular.ttf"]),
        "variants": reports,
        "elapsed_render_and_validation_seconds": round(time.perf_counter() - started, 3),
        "timing_scope": "wall_clock_of_this_render_and_validation_run_including_tts_cache_not_full_production_or_human_time",
        "automation_measurement": {
            "machine_operations_completed": ["data_validation", "layout_generation", "voice_generation_or_cache", "subtitle_generation", "scene_rendering", "assembly", "original_ambience", "audio_mix_loudness", "subtitle_burn_in", "ffprobe_full_decode_qc"],
            "human_operations_not_performed": ["end_to_end_listening", "subtitle_proofreading", "field_testimony_confirmation", "publication_rights_review", "final_editorial_approval", "publication"],
            "actual_human_minutes": None,
            "actual_automation_percentage": None,
            "reason": "Un décompte d'opérations automatiques n'est pas un taux de temps automatisé ; le temps humain de revue n'est pas encore mesuré.",
        },
    }
    report["technical_roughcut_pass"] = (
        all(item["technical_roughcut_pass"] for item in reports)
        and report["source_hash_matches"]
        and report["all_scene_asset_ids_resolve"]
        and report["all_music_asset_ids_resolve"]
        and report["all_asset_paths_exist"]
        and report["all_assets_have_rights_records"]
        and report["font_files_present"]
    )
    report["publication_ready"] = False
    (HERE / "controle-rendu.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    package["package"]["status"] = "roughcut_rendered_pending_human_review"
    package["package"]["updated_at"] = report["generated_at"]
    package["audio"]["loudness"]["measured_integrated_lufs"] = reports[0]["loudness"]["integrated_lufs"]
    package["audio"]["loudness"]["measured_true_peak_dbtp"] = reports[0]["loudness"]["true_peak_dbtp"]
    package["audio"]["loudness"]["preset_status"] = "measured_on_roughcut_listening_pending"
    package["quality"]["automated"].update({
        "source_hash_matches": report["source_hash_matches"],
        "all_scene_asset_ids_resolve": report["all_scene_asset_ids_resolve"],
        "all_music_asset_ids_resolve": report["all_music_asset_ids_resolve"],
        "all_asset_paths_exist": report["all_asset_paths_exist"],
        "all_assets_have_rights_records": report["all_assets_have_rights_records"],
        "all_output_checksums_recorded": True,
        "duration_within_internal_target": all(item["checks"]["duration_within_internal_target"] for item in reports),
        "dimensions_and_fps_match_variant": all(item["checks"]["dimensions_match"] and item["checks"]["fps_match"] for item in reports),
        "audio_stream_present": all(item["checks"]["audio_stream_present"] for item in reports),
        "loudness_measured": all(item["checks"]["loudness_measured"] for item in reports),
        "subtitles_cover_all_narration": all(item["checks"]["subtitle_narration_coverage"] for item in reports),
        "subtitle_timings_monotonic_and_within_video": all(item["checks"]["subtitle_cues_monotonic"] and item["checks"]["subtitle_last_cue_within_video"] for item in reports),
        "text_within_safe_areas": all(item["checks"]["subtitle_boxes_within_safe_areas"] for item in reports),
        "no_black_or_frozen_frames": "not_applicable_static_graphic_layouts_visual_review_pending",
        "no_missing_fonts": report["font_files_present"],
    })
    for result in results:
        variant = next(item for item in package["variants"] if item["id"] == result["variant"]["id"])
        variant["status"] = "roughcut_rendered_pending_human_review"
        variant["render_recipe_hash_sha256"] = report["renderer_sha256"]
        variant["output_checksum_sha256"] = sha256(result["output"])
    package["knowledge"]["lessons_learned"] = [
        "Le découpage initial laissait des sous-titres d'un mot ; une répartition équilibrée par phrase évite les reliquats de moins de quatre mots et privilégie les coupures après virgule, point-virgule ou deux-points.",
        "Chaque variante doit avoir sa propre ambiance : une ambiance plus longue réutilisée dans le court conserverait le fondu de fin du master.",
        "Le texte affiché et le texte prononcé doivent être séparés pour les dates, les sigles et les numéros.",
    ]
    package["history"].append({
        "at": report["generated_at"],
        "actor": "Dobby",
        "event": "roughcut_rendered",
        "source_hash_sha256": package["source"]["source_hash_sha256"],
        "details": "Deux rendus techniques produits ; publication non autorisée et contrôles humains toujours en attente.",
    })
    PACKAGE_PATH.write_text(yaml.safe_dump(package, allow_unicode=True, sort_keys=False), encoding="utf-8")
    print(json.dumps({"technical_roughcut_pass": report["technical_roughcut_pass"], "outputs": [item["output_path"] for item in reports], "report": str(HERE / "controle-rendu.json")}, indent=2, ensure_ascii=False), flush=True)
    return 0 if report["technical_roughcut_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
