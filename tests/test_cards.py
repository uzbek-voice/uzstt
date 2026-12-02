from pathlib import Path

import pytest
import yaml

CARDS = sorted((Path(__file__).parent.parent / "data" / "cards").glob("*.yaml"))
REQUIRED = {"id", "name", "url", "license", "speech_type", "use", "status", "redistribute", "verified"}
STATUSES = {"approved", "needs-permission", "research-only"}


def test_cards_exist():
    assert CARDS


@pytest.mark.parametrize("path", CARDS, ids=lambda p: p.stem)
def test_card_fields(path):
    card = yaml.safe_load(path.read_text(encoding="utf-8"))
    missing = REQUIRED - card.keys()
    assert not missing, f"{path.name}: yetishmayotgan maydonlar {missing}"
    assert card["id"] == path.stem
    assert card["status"] in STATUSES
    if card.get("attribution_required"):
        assert "attribution" in card or "notes" in card
