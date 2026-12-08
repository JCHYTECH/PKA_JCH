"""Tests de régression — inventaire Obsidian : exclusion des dossiers privés/sensibles.

Verrouille le fix du 2026-12-08 : `JCH_PRIVATE/` (secrets : clés API, credentials)
et `_local/` (état runtime) ne doivent JAMAIS être indexés dans `note_index.md`
(généré par `scripts/obsidian_knowledge_inventory.py`).

Contexte du bug : le script scannait `JCH_PRIVATE/notes_apple_secrets/` et en
indexait les titres (des clés API `sk-…`), exposant des secrets dans un fichier
suivi par git. Le hook pre-commit a bloqué le commit ; le fix a ajouté ces deux
dossiers à `SKIP_PARTS`.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import obsidian_knowledge_inventory as oki


def test_skip_parts_excludes_private_dirs():
    assert "JCH_PRIVATE" in oki.SKIP_PARTS
    assert "_local" in oki.SKIP_PARTS


def test_should_scan_rejects_jch_private():
    assert oki.should_scan(
        Path("JCH_PRIVATE/notes_apple_secrets/2026-06-05_openai-api-key.md")
    ) is False


def test_should_scan_rejects_local():
    assert oki.should_scan(Path("_local/sessions/session_x.md")) is False


def test_should_scan_accepts_normal_note():
    assert oki.should_scan(
        Path("JCH_Inbox/03_PROJECTS/08_VETALYX/strategie/note.md")
    ) is True
